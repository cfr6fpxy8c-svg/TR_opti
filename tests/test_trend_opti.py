"""Third paper portfolio (4H + 1H optimise) -- independent of trend4h / trend_combo."""
import pytest

from scanner import persist, trend4h, trend_combo, trend_opti, trend_opti_atr15
from scanner.config import Config
from test_trend_combo import FakeClient, NOW, h1, h4

SYMS = ["AAAUSDT", "BBBUSDT", "CCCUSDT", "DDDUSDT"]


def make_cfg(max_same=3, h1_weight=None):
    opti = {"enabled": True, "startCapital": 500.0, "risk4hPct": 2.0, "risk1hPct": 1.0,
            "maxSameSide": max_same, "trendEma": 5, "h1ChannelBars": 5, "h1TrailBars": 3,
            "h1StopAtr": 2.0, "h1KlineLimit": 1000}
    if h1_weight is not None:
        opti["h1SlotWeight"] = h1_weight
    return Config({
        "trend4h": {"enabled": True, "symbols": SYMS, "trendSymbol": "AAAUSDT", "channelBars": 5,
                    "trailBars": 3, "atrPeriod": 3, "stopAtr": 2.0, "trendEma": 200, "volumeLookback": 3,
                    "volumeMultiple": 2.0, "maxFundingRate": 0.0003, "riskPct": 1.0, "maxPositions": 5,
                    "maxLeverage": 5.0, "startCapital": 500.0, "takerFeePct": 0.05, "slippagePct": 0.025,
                    "klineLimit": 1000},
        "trendOpti": opti,
    })


def test_at_most_n_positions_in_the_same_direction_with_doubled_risk():
    st = trend_opti.combine(None, make_cfg(3), {s: h4() for s in SYMS}, {}, {}, NOW)
    pos = st["book4h"]["positions"]
    assert len(pos) == 3 and all(p["side"] == "LONG" for p in pos)
    assert all(p["stake"] == pytest.approx(10.0) for p in pos)
    rejected = [e for e in st["book4h"]["evaluations"] if not e["taken"]]
    assert [e["symbol"] for e in rejected] == ["DDDUSDT"]
    assert rejected[0]["reasons"] == [trend_opti.side_cap_reason(3)]
    assert st["params"]["trendEma"] == 5 and st["book4h"]["params"]["trendEma"] == 5


def test_1h_reinforcement_counts_towards_the_cap():
    cfg = make_cfg(3)
    st = trend_opti.combine(None, cfg, {"AAAUSDT": h4()}, {"AAAUSDT": h1()}, {}, NOW)
    assert len(st["book1h"]["positions"]) == 1 and st["book1h"]["positions"][0]["stake"] == pytest.approx(5.0)
    full = trend_opti.combine(None, make_cfg(1), {"AAAUSDT": h4()}, {"AAAUSDT": h1()}, {}, NOW)
    assert full["book1h"]["positions"] == []
    assert full["book1h"]["evaluations"][-1]["reasons"] == [trend_opti.side_cap_reason(1)]


def test_1h_still_needs_a_4h_position():
    st = trend_opti.combine(None, make_cfg(), {"AAAUSDT": h4(breakout=False)}, {"AAAUSDT": h1()}, {}, NOW)
    assert st["book1h"]["positions"] == []
    assert trend_combo.GATE_REASON in st["book1h"]["evaluations"][-1]["reasons"]


def test_cap_counts_both_books_and_only_the_same_direction():
    gate = trend_opti.cap_gate({"positions": [{"side": "LONG"}], "pending": [{"side": "LONG"}]}, 3)
    own = {"positions": [{"side": "LONG"}, {"side": "SHORT"}], "pending": []}
    assert gate(own, "X", "LONG", 0) == [trend_opti.side_cap_reason(3)]
    assert gate(own, "X", "SHORT", 0) == []


def _book(*sides):
    return {"positions": [{"side": s} for s in sides], "pending": []}


def test_reinforcement_uses_half_a_slot():
    # Two 4H longs + two 1H longs = 3 slots: a third 4H long no longer fits, nor does another 1H.
    gate4 = trend_opti.cap_gate(_book("LONG", "LONG"), 3, other_weight=0.5)
    assert gate4(_book("LONG", "LONG"), "X", "LONG", 0) == [trend_opti.side_cap_reason(3)]
    assert gate4(_book("LONG"), "X", "LONG", 0) == []          # 1 + 2 x 0.5 + 1 = 3
    gate4_one = trend_opti.cap_gate(_book("LONG"), 3, other_weight=0.5)
    assert gate4_one(_book("LONG", "LONG"), "X", "LONG", 0) == [trend_opti.side_cap_reason(3)]
    assert trend_opti.cap_gate(_book(), 3, other_weight=0.5)(_book("LONG", "LONG"), "X", "LONG", 0) == []
    gate1 = trend_opti.cap_gate(_book("LONG", "LONG"), 3, weight=0.5)
    assert gate1(_book("LONG"), "X", "LONG", 0) == []           # 2 + 0.5 + 0.5 = 3
    assert gate1(_book("LONG", "LONG"), "X", "LONG", 0) == [trend_opti.side_cap_reason(3)]
    assert trend_opti.cap_gate(_book("LONG", "LONG", "LONG"), 3, weight=0.5)(_book(), "X", "LONG", 0) != []


def test_combine_applies_the_half_slot_weight():
    st = trend_opti.combine(None, make_cfg(1, 0.5), {"AAAUSDT": h4()}, {"AAAUSDT": h1()}, {}, NOW)
    assert st["book1h"]["positions"] == [] and st["params"]["h1SlotWeight"] == 0.5
    st = trend_opti.combine(None, make_cfg(2, 0.5), {"AAAUSDT": h4()}, {"AAAUSDT": h1()}, {}, NOW)
    assert len(st["book1h"]["positions"]) == 1


def test_new_slot_rules_restart_from_start_capital_and_keep_a_summary():
    old = trend_opti.combine(None, make_cfg(3), {s: h4() for s in SYMS}, {}, {}, NOW)
    old.pop("rules")  # state written before the slot rules existed
    assert old["book4h"]["positions"]
    new = trend_opti.combine(old, make_cfg(3, 0.5), {}, {}, {}, NOW + 1)
    assert new["startedAt"] == NOW + 1 and new["equity"] == 500.0 and new["book4h"]["positions"] == []
    assert new["previousRuns"][0]["rules"] == "positions-3" and new["previousRuns"][0]["endedAt"] == NOW + 1
    again = trend_opti.combine(new, make_cfg(3, 0.5), {}, {}, {}, NOW + 2)
    assert again["startedAt"] == NOW + 1 and len(again["previousRuns"]) == 1


@pytest.fixture()
def stores(tmp_path, monkeypatch):
    monkeypatch.setattr(persist, "data_dir", lambda: tmp_path / "data")
    monkeypatch.setattr(persist, "frontend_data_dir", lambda: tmp_path / "front")
    return tmp_path


def test_run_writes_only_its_own_file(stores):
    cfg = make_cfg()
    st = trend_opti.run(cfg, FakeClient(), NOW, log=lambda *_: None)
    assert st["lastRun"]["status"] == "ok"
    assert (stores / "data" / trend_opti.FILE).exists()
    assert not (stores / "data" / trend4h.FILE).exists() and not (stores / "data" / trend_combo.FILE).exists()
    assert (stores / "front" / trend_opti.FILE).read_bytes() == (stores / "data" / trend_opti.FILE).read_bytes()


def test_atr15_is_independent_and_starts_without_historical_signals(stores):
    cfg = make_cfg(3, 0.5)
    cfg.raw["trendOptiAtr15"] = {"enabled": True}
    reference = trend_opti.run(cfg, FakeClient(), NOW, log=lambda *_: None)
    before = (stores / "data" / trend_opti.FILE).read_bytes()
    persist.write_data_file(trend_combo.FILE, {"version": 1, "positions": [{"symbol": "AAAUSDT"}]})
    old_combo = (stores / "data" / trend_combo.FILE).read_bytes()
    variant = trend_opti_atr15.run(cfg, FakeClient(), NOW, log=lambda *_: None)
    assert variant["book4h"]["params"]["stopAtr"] == 1.5
    assert variant["book1h"]["params"]["stopAtr"] == 1.5
    assert variant["params"]["h1SlotWeight"] == 0.5
    assert not variant["book4h"]["positions"] and not variant["book1h"]["positions"]
    assert variant["comparison"]["referenceStartEquity"] == reference["stats"]["equityMarked"]
    assert (stores / "data" / trend_opti.FILE).read_bytes() == before
    assert (stores / "data" / trend_opti_atr15.FILE).exists()
    assert (stores / "data" / trend_combo.FILE).read_bytes() == old_combo
    assert cfg.get("trend4h.stopAtr") == cfg.get("trendOpti.h1StopAtr") == 2.0
    again = trend_opti_atr15.run(cfg, FakeClient(), NOW + 600_000, log=lambda *_: None)
    assert again["comparison"] == variant["comparison"]
    assert again["startedAt"] == variant["startedAt"]
    assert (stores / "data" / trend_opti.FILE).read_bytes() == before
    assert (stores / "data" / trend_combo.FILE).read_bytes() == old_combo


def test_atr15_refuses_missing_or_stale_reference(stores):
    cfg = make_cfg(3, 0.5)
    cfg.raw["trendOptiAtr15"] = {"enabled": True}
    with pytest.raises(ValueError, match="référence"):
        trend_opti_atr15.run(cfg, FakeClient(), NOW, log=lambda *_: None)
    assert not (stores / "data" / trend_opti_atr15.FILE).exists()
    reference = trend_opti.run(cfg, FakeClient(), NOW, log=lambda *_: None)
    with pytest.raises(ValueError, match="référence"):
        trend_opti_atr15.run(cfg, FakeClient(), NOW + 300_001, log=lambda *_: None)
    reference["lastRun"]["status"] = "degraded"
    persist.write_data_file(trend_opti.FILE, reference)
    with pytest.raises(ValueError, match="référence"):
        trend_opti_atr15.run(cfg, FakeClient(), NOW, log=lambda *_: None)
    assert not (stores / "data" / trend_opti_atr15.FILE).exists()


def test_atr15_changes_stop_distance_for_both_books():
    cfg = make_cfg(3, 0.5)
    normal = trend_opti.combine(None, cfg, {"AAAUSDT": h4()}, {"AAAUSDT": h1()}, {}, NOW)
    cfg.raw["trend4h"]["stopAtr"] = 1.5
    cfg.raw["trendOpti"]["h1StopAtr"] = 1.5
    variant = trend_opti.combine(None, cfg, {"AAAUSDT": h4()}, {"AAAUSDT": h1()}, {}, NOW)
    for book in ("book4h", "book1h"):
        a = normal[book]["positions"][0]
        b = variant[book]["positions"][0]
        assert b["riskPerUnit"] == pytest.approx(a["riskPerUnit"] * 0.75)
        assert b["stake"] == pytest.approx(a["stake"])


def test_opti_config_is_validated():
    errors = Config({"trend4h": {"symbols": ["BTCUSDT"], "klineLimit": 300},
                     "trendOpti": {"enabled": True, "risk4hPct": 9, "maxSameSide": 0, "trendEma": 300}}).validate()
    assert any("risk4hPct" in e for e in errors) and any("maxSameSide" in e for e in errors)
    assert any("trendEma" in e for e in errors)
    for bad in (0, 1.5, True):
        errors = make_cfg(3, bad).validate()
        assert any("h1SlotWeight" in e for e in errors)
    assert not [e for e in Config.load().validate() if "trendOpti" in e]
    assert Config.load().get("trendOpti.h1SlotWeight") == 0.5
