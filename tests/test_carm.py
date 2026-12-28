from __future__ import annotations

import math

from scanner import carm, carm_research


DAY = 86_400_000
T0 = 1_700_000_000_000


def signal(index, net=1.5, direction="LONG", status=None):
    generated = T0 + index * DAY
    closed = generated + 3_600_000
    if status is None:
        status = "WIN" if net > 0 else "LOSS"
    return {
        "id": "SIG-{0:04d}".format(index),
        "symbol": "BTCUSDT" if index % 2 == 0 else "ETHUSDT",
        "direction": direction,
        "timeframe": "15m",
        "status": status,
        "generatedAt": generated,
        "closedAt": closed,
        "rMultiple": net + 0.08,
        "rMultipleNet": net,
        "score": 70 + index % 25,
        "riskReward": 1.5 + (index % 10) / 5,
        "atrPercent": 0.5 + (index % 6) / 10,
        "relativeVolume": 1.0 + index % 4,
        "rsi": 40 + index % 30,
        "adx": 15 + index % 40,
        "direction": direction,
        "marketRegime": "TRENDING_UP" if direction == "LONG" else "TRENDING_DOWN",
        "htf1dBias": "bullish" if direction == "LONG" else "bearish",
        "htf4hBias": "strong_bullish" if direction == "LONG" else "strong_bearish",
        "htf1hBias": "bullish" if direction == "LONG" else "bearish",
        "components": {"htfAlignment": 15, "marketStructure": 12, "liquiditySmc": 10,
                       "momentum": 8, "volume": 6, "volatility": 3,
                       "riskReward": 6, "context": 4},
        "structure": {"event": "BOS_up" if direction == "LONG" else "BOS_down"},
        "liquiditySweep": {"type": "bullish" if direction == "LONG" else "bearish"},
        "displacement": True,
        "fvg": {"fresh": True},
        "orderBlock": {"fresh": False},
        "fundingRatePct": 0.01,
        "fundingExtreme": False,
        "openInterest": 1000000,
        "session": "LONDON",
    }


def test_features_are_finite_bounded_and_stable():
    row = signal(0)
    features = carm.extract_features(row)
    assert len(features) == len(carm.FEATURE_NAMES)
    assert all(math.isfinite(value) for value in features)
    assert all(-1.0 <= value <= 1.0 for name, value in zip(carm.FEATURE_NAMES, features)
               if name not in ("intercept", "score", "riskReward", "atrPercent", "relativeVolume",
                               "rsi", "adx", "htfAlignment", "marketStructure", "liquiditySmc",
                               "momentum", "volumeComponent", "volatility", "riskRewardComponent",
                               "contextComponent"))
    assert carm.extract_features(row) == features


def test_walk_forward_never_trains_on_outcome_not_closed_before_decision():
    prior = signal(0, net=2.0)
    decision = signal(1, net=-1.0)
    prior["closedAt"] = decision["generatedAt"]
    report = carm.walk_forward([prior, decision])
    by_id = {p["signalId"]: p for p in report["predictions"]}
    assert by_id[decision["id"]]["trainingSamples"] == 0
    assert by_id[decision["id"]]["decision"] == "ABSTAIN"


def test_walk_forward_keeps_decision_shadow_only_and_trains_on_net_r():
    rows = []
    for i in range(90):
        net = 1.8 if i % 3 == 0 else -1.0
        row = signal(i, net=net)
        row["rMultiple"] = 20.0 if net < 0 else -20.0
        rows.append(row)
    report = carm.walk_forward(rows)
    assert report["resolvedWithNetOutcome"] == 90
    assert report["signalsWithWalkForwardPrediction"] > 0
    assert report["evaluableOutOfSampleTrades"] > 0
    assert report["note"].startswith("Shadow only")
    assert len(report["predictions"]) <= carm.MAX_PREDICTIONS
    assert all(p["decision"] in ("PASS", "VETO", "ABSTAIN") for p in report["predictions"])


def test_unresolved_or_gross_only_outcomes_are_never_training_labels():
    rows = [signal(i) for i in range(25)]
    for row in rows:
        row.pop("rMultipleNet", None)
    report = carm.walk_forward(rows)
    assert report["resolvedWithNetOutcome"] == 0
    assert all(p["trainingSamples"] == 0 for p in report["predictions"])
    assert report["baseline"]["trades"] == 0


def test_factor_dsl_rejects_unknown_fields_and_duplicate_hypotheses():
    valid = carm_research._validate({
        "hypotheses": [
            {"feature": "score", "op": "gte", "threshold": 80, "reason": "score high"},
            {"feature": "rawPrice", "op": "gte", "threshold": 1, "reason": "invalid"},
            {"feature": "rsi", "op": "gte", "threshold": 200, "reason": "out of range"},
        ]
    }, previous=set())
    assert len(valid) == 1
    assert valid[0]["key"] == "score:gte:80"


def test_monthly_reservation_has_hard_call_and_reserve_caps():
    now = T0
    state = {"version": 1, "budgetLedger": {}, "research": []}
    for _ in range(100):
        ok, _, budget = carm_research._reserve(state, now)
        assert ok is True
    assert budget["requests"] == 100
    assert budget["reservedUsd"] == 4.0
    ok, reason, budget = carm_research._reserve(state, now)
    assert ok is False
    assert reason == "monthly-call-cap"
    assert budget["requests"] == 100
    assert budget["reservedUsd"] == 4.0


def test_model_call_is_not_attempted_when_credentials_missing():
    state = {"version": 1, "budgetLedger": {}, "research": []}
    rows = [signal(i) for i in range(100)]
    def forbidden(*args, **kwargs):
        raise AssertionError("model must not be called without credentials")
    result = carm_research.run(state, rows, env={}, now_ms=T0, post=forbidden)
    assert result["status"] == "not-configured"
    assert state.get("budgetLedger", {}) == {}


def test_invalid_budget_ledger_fails_closed():
    state = {
        "version": 1,
        "research": [],
        "budgetLedger": {
            "2023-11": {
                "month": "2023-11",
                "requests": True,
                "reservedUsd": 0.0,
                "estimatedUsd": 0.0,
            }
        },
    }
    ok, reason, budget = carm_research._reserve(state, T0)
    assert ok is False
    assert reason == "invalid-budget-ledger-calls"
    assert budget["requests"] is True


def test_paid_research_is_blocked_if_remote_budget_reservation_fails(monkeypatch):
    state = {"version": 1, "budgetLedger": {}, "research": []}
    rows = [signal(i, net=1.5 if i % 3 == 0 else -1.0) for i in range(100)]
    writes = []
    calls = []

    def local_write(name, payload):
        writes.append((name, payload))

    def fail_commit(env, now):
        raise ValueError("remote push unavailable")

    def unexpected_post(*args, **kwargs):
        calls.append(True)
        raise AssertionError("paid request must not run without durable budget state")

    monkeypatch.setattr(carm_research.persist, "write_data_file", local_write)
    monkeypatch.setattr(carm_research, "_commit_reservation", fail_commit)
    result = carm_research.run(
        state, rows,
        env={"GCP_PROJECT": "opti-test1", "GCP_ACCESS_TOKEN": "dummy-token"},
        now_ms=T0, post=unexpected_post,
    )
    assert result["status"] == "reservation-not-persisted"
    assert calls == []
    assert writes
    assert state["budget"]["requests"] == 1
    assert state["budget"]["reservedUsd"] == 0.04

  
def test_estimated_cost_guard_stops_before_five_dollar_target():
    state = {
        "version": 1,
        "research": [],
        "budgetLedger": {
            "2023-11": {
                "month": "2023-11",
                "requests": 10,
                "reservedUsd": 0.4,
                "estimatedUsd": 4.0,
            }
        },
    }
    ok, reason, budget = carm_research._reserve(state, T0)
    assert ok is False
    assert reason == "monthly-estimated-cost-cap"
    assert budget["requests"] == 10
    assert budget["reservedUsd"] == 0.4
