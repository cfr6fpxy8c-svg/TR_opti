"""Mirror the optimised paper portfolio on the Binance USDⓈ-M futures DEMO environment.

The paper portfolio (trend-opti-paper.json) stays the reference: this step only copies its
decisions as testnet orders and measures the execution gap. It never feeds back into the
simulation and, if Binance fails, the paper portfolio is unaffected.

Every run reconciles three views: what the simulation holds, what this mirror believes it
holds (data/execution-testnet.json) and what Binance actually reports.
  * a new simulated position -> market entry + a reduce-only STOP_MARKET algo order;
  * a position the simulation has closed -> cancel the stop + reduce-only market exit;
  * a stop executed by Binance while the simulation still holds -> recorded as a gap, never reopened.
Client ids are derived from the leg id, so a re-run never duplicates an order.
Only demo-fapi.binance.com is reachable (network_security.validate_trading_url).
"""
from __future__ import annotations

import argparse
from decimal import ROUND_DOWN, Decimal
import hashlib
import hmac
import json
import math
import os
from pathlib import Path
import sys
import time
import urllib.error
import urllib.parse
import urllib.request

from . import persist
from .config import Config
from .network_security import MAX_RESPONSE_BYTES, TRADING_TESTNET_BASE, NoRedirects, validate_trading_url

FILE = "execution-testnet.json"
SOURCE = "trend-opti-paper.json"
STATE_VERSION = 1
KEY_ENV, SECRET_ENV = "BINANCE_TESTNET_API_KEY", "BINANCE_TESTNET_API_SECRET"
MAX_EVENTS, MAX_CLOSED = 300, 500
STOPPED = {"TRIGGERED", "FINISHED"}
DEAD = {"CANCELED", "CANCELLED", "EXPIRED", "REJECTED"}


class ExecError(Exception):
    def __init__(self, message: str, code: int | None = None):
        super().__init__(message)
        self.code = code


# ----------------------------------------------------------------------------- client
class TestnetClient:
    """Minimal signed REST client (standard library only) for the futures demo environment."""

    def __init__(self, key: str, secret: str, base: str = TRADING_TESTNET_BASE, opener=None, clock=time.time):
        if not key or not secret:
            raise ExecError("missing testnet API credentials")
        self._key, self._secret = key, secret.encode()
        self.base, self.clock, self.offset_ms = base, clock, 0
        self._opener = opener or urllib.request.build_opener(NoRedirects)

    def _request(self, method: str, path: str, params: dict | None = None, signed: bool = True):
        url = self.base + path
        validate_trading_url(url)
        params = {k: v for k, v in (params or {}).items() if v is not None}
        if signed:
            params["timestamp"] = int(self.clock() * 1000) + self.offset_ms
            params["recvWindow"] = 5000
        query = urllib.parse.urlencode(params)
        if signed:
            query += "&signature=" + hmac.new(self._secret, query.encode(), hashlib.sha256).hexdigest()
        headers = {"X-MBX-APIKEY": self._key, "User-Agent": "tr-opti-testnet-mirror"}
        data = None
        if method == "POST":
            data, headers["Content-Type"] = query.encode(), "application/x-www-form-urlencoded"
        elif query:
            url += "?" + query
        request = urllib.request.Request(url, data=data, method=method, headers=headers)
        try:
            # The URL was checked by validate_trading_url above.
            with self._opener.open(request, timeout=15) as resp:  # nosec B310
                raw = resp.read(MAX_RESPONSE_BYTES + 1)
        except urllib.error.HTTPError as exc:
            raw = exc.read(65536)
            try:
                body = json.loads(raw)
                raise ExecError(f"{path}: {body.get('code')} {body.get('msg')}", body.get("code")) from None
            except (ValueError, AttributeError):
                raise ExecError(f"{path}: HTTP {exc.code}") from None
        except (urllib.error.URLError, TimeoutError, OSError) as exc:
            raise ExecError(f"{path}: network error {type(exc).__name__}") from None
        if len(raw) > MAX_RESPONSE_BYTES:
            raise ExecError(f"{path}: response too large")
        body = json.loads(raw)
        if isinstance(body, dict) and isinstance(body.get("code"), int) and body["code"] < 0:
            raise ExecError(f"{path}: {body['code']} {body.get('msg')}", body["code"])
        return body

    def sync_time(self) -> None:
        server = self._request("GET", "/fapi/v1/time", signed=False)["serverTime"]
        self.offset_ms = int(server) - int(self.clock() * 1000)

    def exchange_info(self) -> dict:
        return self._request("GET", "/fapi/v1/exchangeInfo", signed=False)

    def price(self, symbol: str) -> float:
        return float(self._request("GET", "/fapi/v1/ticker/price", {"symbol": symbol}, signed=False)["price"])

    def hedge_mode(self) -> bool:
        return bool(self._request("GET", "/fapi/v1/positionSide/dual").get("dualSidePosition"))

    def set_leverage(self, symbol: str, leverage: int) -> None:
        self._request("POST", "/fapi/v1/leverage", {"symbol": symbol, "leverage": leverage})

    def _first(self, method: str, paths: tuple[str, ...], params: dict | None = None):
        last = None
        for path in paths:
            try:
                return self._request(method, path, params)
            except ExecError as exc:
                last = exc
        raise last

    def positions(self) -> list:
        return self._first("GET", ("/fapi/v3/positionRisk", "/fapi/v2/positionRisk"))

    def balance(self) -> list:
        return self._first("GET", ("/fapi/v3/balance", "/fapi/v2/balance"))

    def market_order(self, symbol: str, side: str, qty: str, client_id: str, reduce_only: bool) -> dict:
        return self._request("POST", "/fapi/v1/order", {
            "symbol": symbol, "side": side, "type": "MARKET", "quantity": qty,
            "reduceOnly": "true" if reduce_only else None, "newClientOrderId": client_id,
            "newOrderRespType": "RESULT"})

    def query_order(self, symbol: str, client_id: str | None = None, order_id=None) -> dict | None:
        try:
            return self._request("GET", "/fapi/v1/order", {"symbol": symbol, "origClientOrderId": client_id,
                                                          "orderId": order_id})
        except ExecError as exc:
            if exc.code == -2013:  # order does not exist
                return None
            raise

    def stop_order(self, symbol: str, side: str, qty: str, trigger: str, client_id: str) -> dict:
        return self._request("POST", "/fapi/v1/algoOrder", {
            "algoType": "CONDITIONAL", "symbol": symbol, "side": side, "type": "STOP_MARKET",
            "quantity": qty, "triggerPrice": trigger, "reduceOnly": "true",
            "workingType": "CONTRACT_PRICE", "clientAlgoId": client_id})

    def query_stop(self, client_id: str) -> dict | None:
        try:
            return self._request("GET", "/fapi/v1/algoOrder", {"clientAlgoId": client_id})
        except ExecError as exc:
            if exc.code in (-2013, -2011):
                return None
            raise

    def cancel_stop(self, client_id: str) -> None:
        try:
            self._request("DELETE", "/fapi/v1/algoOrder", {"clientAlgoId": client_id})
        except ExecError as exc:
            if exc.code not in (-2011, -2013):  # already gone
                raise

    def open_stops(self) -> list:
        body = self._request("GET", "/fapi/v1/openAlgoOrders")
        return body.get("orders", []) if isinstance(body, dict) else body

    def fills(self, symbol: str, order_id) -> list:
        return self._request("GET", "/fapi/v1/userTrades", {"symbol": symbol, "orderId": order_id})


# ----------------------------------------------------------------------------- helpers
def client_id(leg_id: str, kind: str) -> str:
    return "tro" + hashlib.sha256(f"{leg_id}|{kind}".encode()).hexdigest()[:24]


def _round(value: float, step: str, mode=ROUND_DOWN) -> Decimal:
    s = Decimal(step)
    return ((Decimal(str(value)) / s).to_integral_value(rounding=mode) * s).quantize(s.normalize())


def symbol_rules(info: dict, symbol: str) -> dict:
    row = next((s for s in info.get("symbols", []) if s.get("symbol") == symbol), None)
    if row is None:
        raise ExecError(f"{symbol}: not listed on the demo environment")
    f = {x["filterType"]: x for x in row.get("filters", [])}
    lot = f.get("MARKET_LOT_SIZE") or f.get("LOT_SIZE") or {}
    if Decimal(str(lot.get("stepSize", "0"))) <= 0:
        lot = f.get("LOT_SIZE", {})
    return {"step": str(lot.get("stepSize", "0.001")), "minQty": float(lot.get("minQty", 0)),
            "maxQty": float(lot.get("maxQty", "inf")), "tick": str(f.get("PRICE_FILTER", {}).get("tickSize", "0.01")),
            "minNotional": float(f.get("MIN_NOTIONAL", {}).get("notional", 0))}


def _fill_summary(fills: list) -> dict:
    qty = sum(float(f["qty"]) for f in fills)
    if qty <= 0:
        return {}
    return {"price": sum(float(f["price"]) * float(f["qty"]) for f in fills) / qty, "qty": qty,
            "commission": sum(float(f.get("commission", 0)) for f in fills if f.get("commissionAsset", "USDT") == "USDT"),
            "realizedPnl": sum(float(f.get("realizedPnl", 0)) for f in fills)}


def _order_fill(order: dict | None) -> dict:
    if not order or float(order.get("executedQty") or 0) <= 0:
        return {}
    return {"price": float(order.get("avgPrice") or 0), "qty": float(order["executedQty"]), "orderId": order.get("orderId")}


def resolve_fill(client, symbol: str, order: dict | None, attempts: int = 4, sleep=time.sleep) -> dict:
    """Executed price of a filled order. The demo environment may answer avgPrice "0.0" for a
    FILLED market order: the price is then read back from the order, then from the trade history."""
    fill = _order_fill(order)
    if not fill or fill["price"] > 0:
        return fill
    for i in range(attempts):
        again = _order_fill(client.query_order(symbol, order_id=fill["orderId"]))
        if again.get("price", 0) > 0:
            return {**fill, "price": again["price"]}
        trades = _fill_summary(client.fills(symbol, fill["orderId"]))
        if trades.get("price", 0) > 0:
            return {**fill, "price": trades["price"]}
        if i + 1 < attempts:
            sleep(1)
    raise ExecError(f"{symbol}: executed price of order {fill['orderId']} not available")


def new_state(now_ms: int, cfg: Config) -> dict:
    return {"version": STATE_VERSION, "mode": "testnet", "source": SOURCE, "startedAt": now_ms,
            "scale": float(cfg.get("executionTestnet.scale")), "legs": [], "closed": [], "events": [],
            "leverageSet": [], "stats": {}, "lastRun": None}


def _event(st: dict, now_ms: int, kind: str, text: str) -> None:
    st["events"] = [*st["events"], {"at": now_ms, "kind": kind, "text": text[:300]}][-MAX_EVENTS:]


def desired_legs(paper: dict, started_at: int) -> dict:
    """Open simulated positions, keyed by book + position id, opened after the mirror started."""
    out = {}
    for book in ("book4h", "book1h"):
        for pos in (paper.get(book) or {}).get("positions", []):
            if pos.get("entryTime", 0) >= started_at:
                out[f"{book[4:]}-{pos['id']}"] = (book, pos)
    return out


def sim_trade(paper: dict, book: str, pos_id: str) -> dict | None:
    return next((t for t in (paper.get(book) or {}).get("trades", []) if t.get("id") == pos_id), None)


# ----------------------------------------------------------------------------- reconcile
class Mirror:
    def __init__(self, client: TestnetClient, cfg: Config, now_ms: int, dry_run: bool = False):
        self.c, self.cfg, self.now, self.dry = client, cfg, now_ms, dry_run
        self.scale = float(cfg.get("executionTestnet.scale"))
        self.max_notional = float(cfg.get("executionTestnet.maxOrderNotionalUsdt"))
        self.leverage = int(cfg.get("executionTestnet.leverage"))
        self.rules: dict[str, dict] = {}
        self.plan: list[str] = []
        self.paper: dict = {}
        self.info: dict = {}

    def rule(self, info: dict, sym: str) -> dict:
        if sym not in self.rules:
            self.rules[sym] = symbol_rules(info, sym)
        return self.rules[sym]

    def sync(self, st: dict, paper: dict) -> list[str]:
        errors: list[str] = []
        self.c.sync_time()
        if self.c.hedge_mode():
            raise ExecError("the demo account must use one-way position mode (hedge mode is on)")
        self.paper = paper
        info = self.info = self.c.exchange_info()
        open_stops = {o.get("clientAlgoId"): o for o in self.c.open_stops()}
        want = desired_legs(paper, st["startedAt"])
        known = {leg["id"] for leg in st["legs"]} | {leg["id"] for leg in st["closed"]}
        for leg in list(st["legs"]):
            try:
                self._follow(st, leg, want, paper, open_stops)
            except ExecError as exc:
                errors.append(f"{leg['symbol']}: {exc}")
        for leg_id, (book, pos) in want.items():
            if leg_id in known:
                continue
            try:
                self._open(st, leg_id, book, pos, info)
            except ExecError as exc:
                errors.append(f"{pos['symbol']}: {exc}")
        errors.extend(self._check_positions(st))
        return errors

    def _open(self, st: dict, leg_id: str, book: str, pos: dict, info: dict) -> None:
        sym, side = pos["symbol"], pos["side"]
        r = self.rule(info, sym)
        qty = _round(min(float(pos["qty"]) * self.scale, r["maxQty"]), r["step"])
        notional = float(qty) * float(pos["entryPrice"])
        leg = {"id": leg_id, "book": book[4:], "symbol": sym, "side": side, "simEntryTime": pos["entryTime"],
               "simEntry": pos["entryPrice"], "simStop": pos["stop"], "riskPerUnit": pos["riskPerUnit"],
               "simQty": pos["qty"], "qty": float(qty), "qtyText": str(qty), "openedAt": self.now, "status": "open", "anomalies": []}
        skip = None
        if float(qty) < r["minQty"] or notional < r["minNotional"]:
            skip = f"quantite {qty} sous le minimum Binance"
        elif notional > self.max_notional:
            skip = f"montant {notional:.0f} USDT au-dessus du plafond {self.max_notional:.0f}"
        if skip:
            leg.update(status="skipped", reason=skip, closedAt=self.now)
            self.plan.append(f"ignorer {leg_id}: {skip}")
            if not self.dry:
                st["closed"] = [*st["closed"], leg][-MAX_CLOSED:]
                _event(st, self.now, "skip", f"{sym} {side} non copie : {skip}")
            return
        buy = side == "LONG"
        trigger = _round(pos["stop"], r["tick"], ROUND_DOWN)
        self.plan.append(f"ouvrir {leg_id}: {'BUY' if buy else 'SELL'} {qty} {sym}, stop {trigger}")
        if self.dry:
            return
        if sym not in st["leverageSet"]:
            self.c.set_leverage(sym, self.leverage)
            st["leverageSet"].append(sym)
        cid = client_id(leg_id, "in")
        order = self.c.query_order(sym, cid) or self.c.market_order(sym, "BUY" if buy else "SELL", str(qty), cid, False)
        fill = resolve_fill(self.c, sym, order)
        if not fill:
            raise ExecError(f"entry {cid} not filled (status {order.get('status')})")
        leg.update(entryOrderId=fill["orderId"], entryFill=fill["price"], qty=fill["qty"], stopId=client_id(leg_id, "sl"),
                   entryDelayMs=self.now - pos["entryTime"])
        st["legs"].append(leg)
        try:
            self.c.stop_order(sym, "SELL" if buy else "BUY", str(qty), str(trigger), leg["stopId"])
            leg["stopSnapshot"] = {"at": self.now, "triggerPrice": float(trigger)}
            _event(st, self.now, "open", f"{sym} {side} {qty} a {fill['price']} (simulation {pos['entryPrice']}), stop {trigger}")
        except ExecError as exc:
            # Never keep an unprotected position: close it and record why.
            leg["anomalies"].append(f"stop refuse ({exc}) : position refermee")
            self._exit(st, leg, None, "STOP_REJECTED")

    def _follow(self, st: dict, leg: dict, want: dict, paper: dict, open_stops: dict) -> None:
        leg["stopSnapshot"] = None
        leg.pop("stopSnapshotError", None)
        stop = open_stops.get(leg["stopId"])
        if stop and stop.get("triggerPrice") is not None:
            try:
                trigger = float(stop["triggerPrice"])
                if not math.isfinite(trigger) or trigger <= 0:
                    raise ValueError("invalid trigger price")
                leg["stopSnapshot"] = {"at": self.now, "triggerPrice": trigger}
            except (TypeError, ValueError) as exc:
                leg["stopSnapshotError"] = f"prix du stop Binance indisponible : {exc}"
                if leg["stopSnapshotError"] not in leg["anomalies"]:
                    leg["anomalies"].append(leg["stopSnapshotError"])
        book = "book" + leg["book"]
        if leg["stopId"] not in open_stops:
            algo = self.c.query_stop(leg["stopId"])
            status = str((algo or {}).get("algoStatus", "")).upper()
            if status in STOPPED:
                self._stopped_by_exchange(st, leg, algo, leg["id"] in want)
                return
            if status in DEAD or algo is None:
                leg["anomalies"].append(f"stop {status or 'introuvable'} : reposé")
                n = sum("reposé" in a for a in leg["anomalies"])
                leg["stopId"] = client_id(leg["id"], f"sl{n}")
                self.plan.append(f"reposer le stop de {leg['id']}")
                if not self.dry:
                    r = self.rule(self.info, leg["symbol"])
                    self.c.stop_order(leg["symbol"], "SELL" if leg["side"] == "LONG" else "BUY", leg["qtyText"],
                                      str(_round(leg["simStop"], r["tick"])), leg["stopId"])
                    leg["stopSnapshot"] = {"at": self.now,
                                           "triggerPrice": float(_round(leg["simStop"], r["tick"]))}
        if leg["id"] not in want:
            trade = sim_trade(paper, book, leg["id"].split("-", 1)[1])
            self.plan.append(f"fermer {leg['id']} ({(trade or {}).get('exitReason', 'position absente')})")
            if not self.dry:
                self.c.cancel_stop(leg["stopId"])
                self._exit(st, leg, trade, (trade or {}).get("exitReason", "SIM_CLOSED"))

    def _exit(self, st: dict, leg: dict, trade: dict | None, reason: str) -> None:
        cid = client_id(leg["id"], "out")
        side = "SELL" if leg["side"] == "LONG" else "BUY"
        order = self.c.query_order(leg["symbol"], cid) or self.c.market_order(leg["symbol"], side, leg["qtyText"], cid, True)
        fill = resolve_fill(self.c, leg["symbol"], order)
        if not fill:
            raise ExecError(f"exit {cid} not filled (status {order.get('status')})")
        self._close(st, leg, fill, trade, reason, exit_delay=(self.now - trade["exitTime"]) if trade else None)

    def _stopped_by_exchange(self, st: dict, leg: dict, algo: dict, sim_still_open: bool) -> None:
        order_id = algo.get("actualOrderId") or algo.get("orderId")
        try:
            fill = resolve_fill(self.c, leg["symbol"], self.c.query_order(leg["symbol"], order_id=order_id)) if order_id else {}
        except ExecError:
            fill = {}
        if not fill:
            fill = {"price": float(algo.get("triggerPrice") or leg["simStop"]), "qty": leg["qty"], "orderId": order_id,
                    "estimated": True}
        if sim_still_open:
            leg["anomalies"].append("stop execute par Binance alors que la simulation garde la position")
        self.plan.append(f"stop Binance execute pour {leg['id']}")
        if not self.dry:
            trade = sim_trade(self.paper, "book" + leg["book"], leg["id"].split("-", 1)[1])
            self._close(st, leg, fill, trade, "STOP_BINANCE")

    def _close(self, st: dict, leg: dict, fill: dict, trade: dict | None, reason: str, exit_delay=None) -> None:
        side = 1 if leg["side"] == "LONG" else -1
        entry_fills = _fill_summary(self.c.fills(leg["symbol"], leg["entryOrderId"]))
        exit_fills = _fill_summary(self.c.fills(leg["symbol"], fill["orderId"])) if fill.get("orderId") else {}
        fees = entry_fills.get("commission", 0.0) + exit_fills.get("commission", 0.0)
        risk = leg["riskPerUnit"] * leg["qty"]
        exit_price = exit_fills.get("price") or fill["price"]
        entry_price = entry_fills.get("price") or leg["entryFill"]
        r_real = (side * (exit_price - entry_price) * leg["qty"] - fees) / risk if risk > 0 else None
        leg.update(status="closed", closedAt=self.now, exitReason=reason, exitFill=exit_price,
                   exitEstimated=bool(fill.get("estimated")), entryFill=entry_price, fees=round(fees, 6),
                   rReal=round(r_real, 4) if r_real is not None else None, exitDelayMs=exit_delay,
                   simExit=(trade or {}).get("exitPrice"), simReason=(trade or {}).get("exitReason"),
                   rSim=(trade or {}).get("rNet"))
        leg["entryGapPct"] = round(100 * side * (entry_price - leg["simEntry"]) / leg["simEntry"], 4)
        if leg["simExit"]:
            leg["exitGapPct"] = round(-100 * side * (exit_price - leg["simExit"]) / leg["simExit"], 4)
        st["legs"] = [x for x in st["legs"] if x["id"] != leg["id"]]
        st["closed"] = [*st["closed"], leg][-MAX_CLOSED:]
        _event(st, self.now, "close", f"{leg['symbol']} {leg['side']} ferme ({reason}) a {exit_price}, "
               f"R reel {leg['rReal']} / simulation {leg['rSim']}")

    def _check_positions(self, st: dict) -> list[str]:
        expected: dict[str, float] = {}
        for leg in st["legs"]:
            expected[leg["symbol"]] = expected.get(leg["symbol"], 0.0) + (leg["qty"] if leg["side"] == "LONG" else -leg["qty"])
        rows = {p["symbol"]: p for p in self.c.positions() if float(p.get("positionAmt", 0))}
        actual = {sym: float(p["positionAmt"]) for sym, p in rows.items()}
        problems = []
        for sym in set(expected) | set(actual):
            if abs(expected.get(sym, 0.0) - actual.get(sym, 0.0)) > 1e-9:
                problems.append(f"{sym}: Binance {actual.get(sym, 0.0)} contre {expected.get(sym, 0.0)} attendu")
        st["positionCheck"] = {"at": self.now, "ok": not problems, "binance": actual}
        for leg in st["legs"]:
            if leg.get("stopSnapshotError"):
                problems.append(f"{leg['symbol']}: {leg['stopSnapshotError']}")
            leg["valuation"] = None
            row = rows.get(leg["symbol"], {})
            try:
                mark = float(row["markPrice"])
                if not math.isfinite(mark) or mark <= 0:
                    raise ValueError("invalid mark price")
                side = 1 if leg["side"] == "LONG" else -1
                pnl = side * (mark - leg["entryFill"]) * leg["qty"]
                single = sum(x["symbol"] == leg["symbol"] for x in st["legs"]) == 1
                estimated = not (single and abs(actual.get(leg["symbol"], 0) - expected[leg["symbol"]]) <= 1e-9)
                if not estimated:
                    pnl = float(row["unRealizedProfit"])
                    if not math.isfinite(pnl):
                        raise ValueError("invalid unrealized profit")
                risk = leg["riskPerUnit"] * leg["qty"]
                leg["valuation"] = {"at": self.now, "markPrice": mark, "pnlUsdt": round(pnl, 6),
                                    "rGross": round(pnl / risk, 4) if risk > 0 else None,
                                    "estimated": estimated}
                for source, target in (("leverage", "leverage"), ("positionInitialMargin", "marginUsdt"),
                                       ("liquidationPrice", "liquidationPrice")):
                    value = row.get(source)
                    if value is not None:
                        number = float(value)
                        if not math.isfinite(number) or number < 0:
                            raise ValueError(f"invalid {source}")
                        leg["valuation"][target] = number
                leg["valuation"]["sharedSymbol"] = not single
            except (KeyError, TypeError, ValueError) as exc:
                leg["valuation"] = None
                problems.append(f"{leg['symbol']}: valorisation indisponible ({exc})")
            if leg.get("entryFeesUsdt") is None:
                try:
                    fills = self.c.fills(leg["symbol"], leg["entryOrderId"])
                    if not fills or any(f.get("commissionAsset") != "USDT" for f in fills):
                        raise ExecError("commissions d'entree USDT indisponibles")
                    fees = sum(float(f["commission"]) for f in fills)
                    if not math.isfinite(fees) or fees < 0:
                        raise ExecError("commissions d'entree invalides")
                    leg["entryFeesUsdt"] = round(fees, 6)
                except (ExecError, KeyError, TypeError, ValueError) as exc:
                    problems.append(f"{leg['symbol']}: {exc}")
        return problems



def compute_stats(st: dict) -> dict:
    done = [x for x in st["closed"] if x.get("status") == "closed"]
    avg = lambda key: round(sum(x[key] for x in done if x.get(key) is not None) / max(1, sum(x.get(key) is not None for x in done)), 4)
    paired = [x for x in done if x.get("rReal") is not None and x.get("rSim") is not None]
    valuations = [x.get("valuation") for x in st["legs"]]
    entry_fees = [x.get("entryFeesUsdt") for x in st["legs"]]
    return {"open": len(st["legs"]), "closed": len(done), "skipped": sum(x.get("status") == "skipped" for x in st["closed"]),
            "latentPnlUsdt": round(sum(v["pnlUsdt"] for v in valuations), 6) if all(valuations) else None,
            "realizedPnlUsdt": round(sum((1 if x["side"] == "LONG" else -1) *
                (x["exitFill"] - x["entryFill"]) * x["qty"] - x["fees"] for x in done), 6)
                if all(all(x.get(k) is not None for k in ("exitFill", "entryFill", "qty", "fees")) for x in done) else None,
            "anomalies": sum(len(x.get("anomalies", [])) for x in [*st["legs"], *st["closed"]]),
            "avgEntryGapPct": avg("entryGapPct") if done else None, "avgExitGapPct": avg("exitGapPct") if done else None,
            "feesUsdt": round(sum(x.get("fees", 0) for x in done) + sum(entry_fees), 4)
                if all(f is not None for f in entry_fees) else None,
            "sumRReal": round(sum(x["rReal"] for x in paired), 4), "sumRSim": round(sum(x["rSim"] for x in paired), 4),
            "avgDeltaR": round(sum(x["rReal"] - x["rSim"] for x in paired) / len(paired), 4) if paired else None}


def load_keys(env=None, keys_file: str | None = None) -> tuple[str, str]:
    env = os.environ if env is None else env
    key, secret = env.get(KEY_ENV, ""), env.get(SECRET_ENV, "")
    if keys_file and not (key and secret):
        for line in Path(keys_file).read_text(encoding="utf-8").splitlines():
            name, _, value = line.strip().partition("=")
            if name == KEY_ENV:
                key = value.strip()
            elif name == SECRET_ENV:
                secret = value.strip()
    return key, secret


def run(cfg: Config, client: TestnetClient | None = None, now_ms: int | None = None, log=print,
        env=None, keys_file: str | None = None, dry_run: bool = False, force: bool = False) -> dict | None:
    """``force``: the Cloud Run job only runs when GitHub decided to call it, so it ignores ``enabled``."""
    now = now_ms or int(time.time() * 1000)
    if not force and not cfg.get("executionTestnet.enabled", False):
        log("execution-testnet: disabled")
        return None
    state = persist.load_json(FILE, None)
    st = state if state and state.get("version") == STATE_VERSION else new_state(now, cfg)
    st["scale"] = float(cfg.get("executionTestnet.scale"))
    paper = persist.load_json(SOURCE, None) or {}
    if client is None:
        key, secret = load_keys(env, keys_file)
        if not (key and secret):
            st["lastRun"] = {"at": now, "status": "not-configured", "errors": []}
            st["stats"] = compute_stats(st)
            if not dry_run:
                persist.write_data_file(FILE, st)
            log("execution-testnet: not configured (no testnet API keys)")
            return st
        client = TestnetClient(key, secret)
    mirror = Mirror(client, cfg, now, dry_run)
    for leg in st["legs"]:
        leg["valuation"] = None
        leg["stopSnapshot"] = None
    try:
        errors = mirror.sync(st, paper) if paper.get("version") else ["simulation indisponible"]
        status = "ok" if not errors else "degraded"
    except ExecError as exc:
        errors, status = [str(exc)], "error"
    if dry_run:
        for line in mirror.plan or ["rien a faire"]:
            log(f"[dry-run] {line}")
        log(f"execution-testnet dry-run: {status} {'; '.join(errors)}")
        return st
    try:
        bal = next((b for b in client.balance() if b.get("asset") == "USDT"), None)
        st["account"] = {"balanceUsdt": float(bal.get("balance")), "availableUsdt": float(bal.get("availableBalance", 0))} if bal else None
    except ExecError as exc:
        errors.append(str(exc))
    if errors and status == "ok":
        status = "degraded"
    st["stats"] = compute_stats(st)
    st["lastRun"] = {"at": now, "status": status, "errors": errors[:10]}
    st["generatedAt"] = now
    persist.write_data_file(FILE, st)
    s = st["stats"]
    log(f"execution-testnet: {status} | open {s['open']} | closed {s['closed']} | anomalies {s['anomalies']}"
        + (f" | errors: {'; '.join(errors)}" if errors else ""))
    return st


def smoke_test(client: TestnetClient, log=print, symbol: str = "BTCUSDT", flatten: bool = False) -> bool:
    """Exercise every route once on the demo account with the minimum size, then flatten. Writes nothing.

    ``flatten`` first closes a leftover position on ``symbol`` (only before the copy is activated)."""
    tag = f"smoke{int(time.time())}"
    client.sync_time()
    log(f"horloge recalee ({client.offset_ms} ms), mode hedge: {client.hedge_mode()}")
    r = symbol_rules(client.exchange_info(), symbol)
    bal = next((b for b in client.balance() if b.get("asset") == "USDT"), {})
    log(f"solde test USDT: {bal.get('balance')} | regles {symbol}: {r}")
    position = lambda: {p["symbol"]: float(p.get("positionAmt", 0)) for p in client.positions()}.get(symbol, 0.0)
    before = position()
    if before and not flatten:
        log(f"position {symbol} deja ouverte ({before}) : test annule ; relancer avec --flatten pour la fermer")
        return False
    if before:
        left = _round(abs(before), r["step"])
        done = resolve_fill(client, symbol, client.market_order(symbol, "SELL" if before > 0 else "BUY", str(left),
                                                                 client_id(tag, "flat"), True))
        log(f"position restante {before} fermee a {done.get('price')} ; position maintenant {position()}")
    qty = max(_round(r["minQty"], r["step"]), _round(1.2 * r["minNotional"] / client.price(symbol), r["step"]) + Decimal(r["step"]))
    ok = False
    try:
        fill = resolve_fill(client, symbol, client.market_order(symbol, "BUY", str(qty), client_id(tag, "in"), False))
        log(f"achat {qty} {symbol} execute a {fill['price']} (ordre {fill['orderId']})")
        sid = client_id(tag, "sl")
        client.stop_order(symbol, "SELL", str(qty), str(_round(fill["price"] * 0.9, r["tick"])), sid)
        open_ids = {o.get("clientAlgoId") for o in client.open_stops()}
        algo = client.query_stop(sid) or {}
        log(f"stop pose a {_round(fill['price'] * 0.9, r['tick'])}: present dans les ordres ouverts={sid in open_ids}, "
            f"statut={algo.get('algoStatus')}")
        client.cancel_stop(sid)
        log(f"stop annule: statut={(client.query_stop(sid) or {}).get('algoStatus')}")
        ok = sid in open_ids
    except Exception as exc:  # report everything, then always flatten below
        log(f"ERREUR: {type(exc).__name__}: {exc}")
    finally:
        left = position()
        if left:
            out = resolve_fill(client, symbol, client.market_order(symbol, "SELL" if left > 0 else "BUY",
                                                                    str(_round(abs(left), r["step"])), client_id(tag, "out"), True))
            fills = _fill_summary(client.fills(symbol, out["orderId"]))
            log(f"vente {abs(left)} a {out['price']} | frais {fills.get('commission')} USDT")
    after = position()
    log(f"position finale {symbol}: {after} | test {'REUSSI' if ok and after == 0.0 else 'ECHOUE'}")
    return ok and after == 0.0


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description="Mirror the optimised paper portfolio on the Binance futures demo")
    parser.add_argument("--config", default=None)
    parser.add_argument("--keys-file", default=None, help="local file with KEY=VALUE lines (never commit it)")
    parser.add_argument("--dry-run", action="store_true", help="read Binance and print the plan, place nothing")
    parser.add_argument("--smoke-test", action="store_true",
                        help="one minimum-size order + stop + cancel + close on the demo account, then exit")
    parser.add_argument("--flatten", action="store_true",
                        help="with --smoke-test: first close a leftover BTCUSDT position (before activation only)")
    args = parser.parse_args(argv)
    if args.smoke_test:
        key, secret = load_keys(None, args.keys_file)
        try:
            return 0 if smoke_test(TestnetClient(key, secret), flatten=args.flatten) else 1
        except Exception as exc:
            print(f"smoke test failed: {type(exc).__name__}: {exc}")
            return 1
    cfg = Config.load(args.config)
    problems = cfg.validate()
    if problems:
        print("config invalid: " + "; ".join(problems), file=sys.stderr)
        return 1
    run(cfg, keys_file=args.keys_file, dry_run=args.dry_run)
    return 0


if __name__ == "__main__":
    sys.exit(main())
