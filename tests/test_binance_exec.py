"""Binance futures DEMO mirror of the optimised paper portfolio (fake exchange, no network)."""
import hashlib
import hmac
import io
import json
import urllib.parse

import pytest

from scanner import binance_exec as bx
from scanner import persist
from scanner.config import Config
from scanner.network_security import validate_trading_url

T0 = 1_800_000_000_000
H = 3_600_000
INFO = {"symbols": [{"symbol": s, "filters": [
    {"filterType": "MARKET_LOT_SIZE", "stepSize": "0.001", "minQty": "0.001", "maxQty": "1000"},
    {"filterType": "PRICE_FILTER", "tickSize": "0.1"}, {"filterType": "MIN_NOTIONAL", "notional": "100"}]}
    for s in ("BTCUSDT", "ETHUSDT")]}


class FakeBinance:
    def __init__(self, price=100.0, hedge=False, reject_stop=False, zero_avg=False):
        self.px, self.hedge, self.reject_stop, self.zero_avg = price, hedge, reject_stop, zero_avg
        self.offset_ms = 0
        self.orders, self.algos, self.pos, self.calls = {}, {}, {}, []

    def sync_time(self): pass
    def exchange_info(self): return INFO
    def hedge_mode(self): return self.hedge
    def set_leverage(self, s, lev): self.calls.append(("leverage", s, lev))
    def balance(self): return [{"asset": "USDT", "balance": "5000", "availableBalance": "4000"}]
    def positions(self):
        return [{"symbol": s, "positionAmt": str(q), "markPrice": str(self.px),
                 "unRealizedProfit": "0"} for s, q in self.pos.items()]
    def open_stops(self):
        return [{"clientAlgoId": c, "triggerPrice": a["triggerPrice"]}
                for c, a in self.algos.items() if a["algoStatus"] == "NEW"]
    def query_stop(self, cid): return self.algos.get(cid)

    def market_order(self, symbol, side, qty, cid, reduce_only):
        self.calls.append(("market", symbol, side, qty, reduce_only))
        oid = len(self.orders) + 1
        self.orders[cid] = {"orderId": oid, "status": "FILLED", "avgPrice": str(self.px), "executedQty": qty}
        self.pos[symbol] = round(self.pos.get(symbol, 0) + (float(qty) if side == "BUY" else -float(qty)), 9)
        return {**self.orders[cid], "avgPrice": "0.0"} if self.zero_avg else self.orders[cid]

    def price(self, symbol):
        return self.px

    def query_order(self, symbol, cid=None, order_id=None):
        if cid:
            return self.orders.get(cid)
        return next((o for o in self.orders.values() if o["orderId"] == order_id), None)

    def stop_order(self, symbol, side, qty, trigger, cid):
        self.calls.append(("stop", symbol, side, qty, trigger))
        if self.reject_stop:
            raise bx.ExecError("-2021 Order would immediately trigger.", -2021)
        self.algos[cid] = {"clientAlgoId": cid, "algoStatus": "NEW", "symbol": symbol, "side": side, "qty": qty,
                           "triggerPrice": trigger}

    def cancel_stop(self, cid):
        self.calls.append(("cancel", cid))
        if cid in self.algos:
            self.algos[cid]["algoStatus"] = "CANCELED"

    def trigger(self, cid, price):
        a = self.algos[cid]
        self.px = price
        order = self.market_order(a["symbol"], a["side"], a["qty"], cid + "x", True)
        a.update(algoStatus="FINISHED", actualOrderId=order["orderId"])

    def fills(self, symbol, order_id):
        o = next(o for o in self.orders.values() if o["orderId"] == order_id)
        return [{"price": o["avgPrice"], "qty": o["executedQty"], "commission": str(float(o["avgPrice"]) * float(o["executedQty"]) * .0005),
                 "commissionAsset": "USDT", "realizedPnl": "0"}]


def cfg(**over):
    data = {"trend4h": {"symbols": ["BTCUSDT", "ETHUSDT"], "klineLimit": 1000},
            "trendOpti": {"enabled": True, "startCapital": 500.0, "risk4hPct": 2.0, "risk1hPct": 1.0, "maxSameSide": 3,
                          "h1SlotWeight": 0.5, "trendEma": 300, "h1ChannelBars": 160, "h1TrailBars": 40,
                          "h1StopAtr": 2.0, "h1KlineLimit": 1000},
            "executionTestnet": {"enabled": True, "scale": 10, "maxOrderNotionalUsdt": 10000, "leverage": 5, **over}}
    return Config(data)


def pos(sym="BTCUSDT", side="LONG", entry=100.0, t=T0 + H, qty=0.5, risk=2.0):
    s = 1 if side == "LONG" else -1
    return {"id": f"{sym}-{t}", "symbol": sym, "side": side, "entryTime": t, "entryPrice": entry,
            "riskPerUnit": risk, "stop": entry - s * risk, "qty": qty}


def paper(p4=(), p1=(), trades4=()):
    return {"version": 1, "book4h": {"positions": list(p4), "trades": list(trades4)}, "book1h": {"positions": list(p1), "trades": []}}


@pytest.fixture()
def store(tmp_path, monkeypatch):
    monkeypatch.setattr(persist, "data_dir", lambda: tmp_path / "data")
    monkeypatch.setattr(persist, "frontend_data_dir", lambda: tmp_path / "front")
    state = {}

    def go(p, client, now, config=None):
        persist.write_data_file(bx.SOURCE, p)
        state["st"] = bx.run(config or cfg(), client, now, log=lambda *_: None)
        return state["st"]
    return go


def test_only_the_demo_host_and_known_routes_are_allowed():
    validate_trading_url("https://demo-fapi.binance.com/fapi/v1/order")
    for url in ("https://fapi.binance.com/fapi/v1/order", "https://demo-fapi.binance.com/fapi/v1/withdraw",
                "http://demo-fapi.binance.com/fapi/v1/order", "https://demo-fapi.binance.com.evil.io/fapi/v1/order"):
        with pytest.raises(ValueError):
            validate_trading_url(url)


def test_requests_are_signed_and_the_secret_never_travels():
    seen = {}

    class Opener:
        def open(self, request, timeout):
            seen["req"] = request
            return io.BytesIO(b'{"dualSidePosition": false}')

    c = bx.TestnetClient("KEY", "SECRET", opener=Opener(), clock=lambda: 1.0)
    assert c.hedge_mode() is False
    req = seen["req"]
    query = urllib.parse.urlsplit(req.full_url).query
    payload, sig = query.rsplit("&signature=", 1)
    assert sig == hmac.new(b"SECRET", payload.encode(), hashlib.sha256).hexdigest()
    assert req.get_header("X-mbx-apikey") == "KEY" and "SECRET" not in req.full_url


def test_new_position_is_copied_once_with_scaled_size_and_exchange_stop(store):
    ex = FakeBinance()
    store(paper(), ex, T0)  # first run fixes the start: nothing before it is copied
    st = store(paper([pos()]), ex, T0 + H + 60_000)
    assert [c[:5] for c in ex.calls if c[0] in ("market", "stop")] == [
        ("market", "BTCUSDT", "BUY", "5.000", False), ("stop", "BTCUSDT", "SELL", "5.000", "98.0")]
    assert st["lastRun"]["status"] == "ok" and st["legs"][0]["entryDelayMs"] == 60_000
    store(paper([pos()]), ex, T0 + 2 * H)
    assert sum(c[0] == "market" for c in ex.calls) == 1
    assert st["legs"][0]["stopSnapshot"]["triggerPrice"] == 98


@pytest.mark.parametrize("side, mark, pnl", [("LONG", 102, 10), ("SHORT", 98, 10), ("LONG", 98, -10)])
def test_open_position_reports_exchange_pnl_and_entry_commission(store, side, mark, pnl):
    ex = FakeBinance()
    store(paper(), ex, T0)
    p = pos(side=side)
    store(paper([p]), ex, T0 + H)
    ex.positions = lambda: [{"symbol": "BTCUSDT", "positionAmt": str(5 if side == "LONG" else -5),
                             "markPrice": str(mark), "unRealizedProfit": str(pnl)}]
    st = store(paper([p]), ex, T0 + 2 * H)
    v = st["legs"][0]["valuation"]
    assert v["pnlUsdt"] == pnl and v["rGross"] == pnl / 10
    assert not v["estimated"]
    assert st["stats"]["latentPnlUsdt"] == pnl
    assert st["stats"]["feesUsdt"] == .25
    assert st["stats"]["realizedPnlUsdt"] == 0
    assert sum(c[0] == "market" for c in ex.calls) == 1


def test_shared_symbol_is_estimated_per_leg_without_repeating_exchange_pnl(store):
    ex = FakeBinance()
    store(paper(), ex, T0)
    p = pos()
    store(paper([p], [p]), ex, T0 + H)
    ex.px = 102
    st = store(paper([p], [p]), ex, T0 + 2 * H)
    assert len(st["legs"]) == 2
    assert all(l["valuation"]["estimated"] for l in st["legs"])
    assert st["stats"]["latentPnlUsdt"] == 20


def test_missing_mark_clears_previous_valuation_and_reports_unknown_total(store):
    ex = FakeBinance()
    store(paper(), ex, T0)
    p = pos()
    store(paper([p]), ex, T0 + H)
    ex.positions = lambda: [{"symbol": "BTCUSDT", "positionAmt": "5"}]
    st = store(paper([p]), ex, T0 + 2 * H)
    assert st["legs"][0]["valuation"] is None
    assert st["stats"]["latentPnlUsdt"] is None
    assert st["lastRun"]["status"] == "degraded"
    assert "valorisation" in st["lastRun"]["errors"][0]


def test_position_card_fields_preserve_exchange_values_and_shared_margin(store):
    ex = FakeBinance()
    store(paper(), ex, T0)
    p = pos()
    store(paper([p], [p]), ex, T0 + H)
    ex.positions = lambda: [{"symbol": "BTCUSDT", "positionAmt": "10", "markPrice": "102",
        "unRealizedProfit": "20", "leverage": "5", "positionInitialMargin": "204", "liquidationPrice": "80"}]
    st = store(paper([p], [p]), ex, T0 + 2 * H)
    for leg in st["legs"]:
        assert leg["valuation"]["marginUsdt"] == 204
        assert leg["valuation"]["sharedSymbol"] is True
        assert leg["valuation"]["leverage"] == 5
        assert leg["valuation"]["liquidationPrice"] == 80
        assert leg["stopSnapshot"]["triggerPrice"] == 98


def test_invalid_stop_display_does_not_block_simulation_exit(store):
    ex = FakeBinance()
    store(paper(), ex, T0)
    st = store(paper([pos()]), ex, T0 + H)
    ex.algos[st["legs"][0]["stopId"]]["triggerPrice"] = "invalid"
    st = store(paper(), ex, T0 + 2 * H)
    assert st["legs"] == []
    assert len(st["closed"]) == 1
    assert st["closed"][0]["stopSnapshot"] is None


def test_positions_opened_before_the_mirror_started_are_not_copied(store):
    ex = FakeBinance()
    st = store(paper([pos(t=T0 - H)]), ex, T0)
    assert st["legs"] == [] and not ex.calls


def test_simulated_exit_cancels_the_stop_and_closes_reduce_only(store):
    ex = FakeBinance()
    store(paper(), ex, T0)
    p = pos()
    store(paper([p]), ex, T0 + H)
    ex.px = 106.0
    trade = {"id": p["id"], "exitPrice": 105.0, "exitReason": "TRAIL", "exitTime": T0 + 5 * H, "rNet": 2.4}
    st = store(paper(trades4=[trade]), ex, T0 + 5 * H + 60_000)
    assert ("cancel", st["closed"][0]["stopId"]) in ex.calls
    assert ex.calls[-1][:5] == ("market", "BTCUSDT", "SELL", "5.000", True) and ex.pos["BTCUSDT"] == 0
    leg = st["closed"][0]
    assert leg["exitReason"] == "TRAIL" and leg["rSim"] == 2.4
    assert leg["rReal"] == pytest.approx((6 * 5 - (100 + 106) * 5 * .0005) / (2 * 5), rel=1e-6)
    assert leg["exitGapPct"] == pytest.approx(-100 * 1 / 105, rel=1e-4)  # sold above the simulated exit: positive is worse
    assert st["positionCheck"]["ok"]


def test_stop_hit_on_binance_before_the_simulation_is_a_gap_and_never_reopened(store):
    ex = FakeBinance()
    store(paper(), ex, T0)
    p = pos()
    st = store(paper([p]), ex, T0 + H)
    ex.trigger(st["legs"][0]["stopId"], 97.9)
    st = store(paper([p]), ex, T0 + 2 * H)
    leg = st["closed"][0]
    assert leg["exitReason"] == "STOP_BINANCE" and leg["exitFill"] == 97.9 and leg["anomalies"]
    store(paper([p]), ex, T0 + 3 * H)
    assert sum(c[0] == "market" and not c[4] for c in ex.calls) == 1 and ex.pos["BTCUSDT"] == 0


def test_rejected_stop_never_leaves_an_unprotected_position(store):
    ex = FakeBinance(reject_stop=True)
    store(paper(), ex, T0)
    st = store(paper([pos()]), ex, T0 + H)
    assert st["legs"] == [] and st["closed"][0]["exitReason"] == "STOP_REJECTED" and ex.pos["BTCUSDT"] == 0


def test_too_small_or_too_large_orders_are_skipped(store):
    ex = FakeBinance()
    store(paper(), ex, T0)
    st = store(paper([pos(qty=0.01), pos("ETHUSDT", qty=50.0)]), ex, T0 + H)
    reasons = sorted(x["reason"] for x in st["closed"])
    assert "minimum" in reasons[1] and "plafond" in reasons[0] and not ex.calls


def test_hedge_mode_is_refused_without_any_order(store):
    ex = FakeBinance(hedge=True)
    store(paper(), ex, T0)
    st = store(paper([pos()]), ex, T0 + H)
    assert st["lastRun"]["status"] == "error" and not [c for c in ex.calls if c[0] == "market"]


def test_unexpected_binance_position_is_reported(store):
    ex = FakeBinance()
    ex.pos["ETHUSDT"] = 1.0
    st = store(paper(), ex, T0)
    assert st["lastRun"]["status"] == "degraded" and not st["positionCheck"]["ok"]


def test_without_keys_the_step_reports_not_configured(store, monkeypatch):
    persist.write_data_file(bx.SOURCE, paper())
    st = bx.run(cfg(), None, T0, log=lambda *_: None, env={})
    assert st["lastRun"]["status"] == "not-configured"
    assert persist.load_json(bx.FILE, None)["version"] == 1


def test_config_is_validated():
    assert not [e for e in cfg().validate() if "executionTestnet" in e]
    errors = cfg(scale=0, maxOrderNotionalUsdt=-1, leverage=50).validate()
    assert sum("executionTestnet" in e for e in errors) == 3
    assert not [e for e in Config.load().validate() if "executionTestnet" in e]


def test_zero_average_price_from_the_demo_is_read_back_from_the_trades(store):
    ex = FakeBinance(zero_avg=True)
    store(paper(), ex, T0)
    st = store(paper([pos()]), ex, T0 + H)
    assert st["legs"][0]["entryFill"] == 100.0
    assert ("stop", "BTCUSDT", "SELL", "5.000", "98.0") in [c[:5] for c in ex.calls]


def test_smoke_test_flattens_a_leftover_and_always_closes_its_own_position():
    logs = []
    ex = FakeBinance(zero_avg=True)
    ex.pos["BTCUSDT"] = 0.002
    assert bx.smoke_test(ex, log=logs.append) is False and ex.pos["BTCUSDT"] == 0.002
    assert bx.smoke_test(ex, log=logs.append, flatten=True) is True and ex.pos["BTCUSDT"] == 0
    failing = FakeBinance(zero_avg=True, reject_stop=True)
    assert bx.smoke_test(failing, log=logs.append) is False and failing.pos["BTCUSDT"] == 0
