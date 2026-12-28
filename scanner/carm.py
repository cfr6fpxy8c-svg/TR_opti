"""CARM walk-forward meta-labeler for shadow-only signal evaluation.

Normal execution is local-only and never calls a model. Decisions cannot change
signal generation, trade levels, risk sizing, or orders.
"""
from __future__ import annotations

import argparse
import datetime as dt
import json
import math
import sys
import time
from typing import Any

from . import persist

FILE = "carm.json"
VERSION = 1
MIN_TRAIN_SAMPLES = 50
MIN_CLASS_SAMPLES = 8
MAX_PREDICTIONS = 800

FEATURE_NAMES = (
    "intercept", "score", "riskReward", "atrPercent", "relativeVolume",
    "rsi", "adx", "direction", "bias1d", "bias4h", "bias1h",
    "regimeAlignment", "htfAlignment", "marketStructure", "liquiditySmc",
    "momentum", "volumeComponent", "volatility", "riskRewardComponent",
    "contextComponent", "structureAlignment", "sweepAlignment", "displacement",
    "fvgFresh", "orderBlockFresh", "fundingRate", "fundingAvailable",
    "fundingExtreme", "openInterestAvailable", "sessionAsia", "sessionLondon",
    "sessionNewYork", "sessionOff",
)


def _number(value: Any) -> float | None:
    if isinstance(value, bool) or not isinstance(value, (int, float)):
        return None
    value = float(value)
    return value if math.isfinite(value) else None


def _clip(value: float, low: float, high: float) -> float:
    return min(high, max(low, value))


def _unit(value: Any, high: float) -> float:
    x = _number(value)
    return _clip(x / high, 0.0, 1.0) if x is not None and high > 0 else 0.0


def _bias(value: Any) -> float:
    return {
        "strong_bullish": 1.0, "bullish": 0.5,
        "strong_bearish": -1.0, "bearish": -0.5, "neutral": 0.0,
    }.get(str(value or "").lower(), 0.0)


def extract_features(signal: dict) -> list[float]:
    """Bounded feature vector using only fields frozen when the signal was created."""
    direction = 1.0 if signal.get("direction") == "LONG" else -1.0 if signal.get("direction") == "SHORT" else 0.0
    regime = str(signal.get("marketRegime") or "").upper()
    regime_sign = 1.0 if regime.endswith("_UP") or regime == "TRENDING_UP" else (
        -1.0 if regime.endswith("_DOWN") or regime == "TRENDING_DOWN" else 0.0)
    components = signal.get("components") if isinstance(signal.get("components"), dict) else {}
    structure = signal.get("structure") if isinstance(signal.get("structure"), dict) else {}
    sweep = signal.get("liquiditySweep") if isinstance(signal.get("liquiditySweep"), dict) else {}
    fvg = signal.get("fvg") if isinstance(signal.get("fvg"), dict) else {}
    ob = signal.get("orderBlock") if isinstance(signal.get("orderBlock"), dict) else {}
    funding = _number(signal.get("fundingRatePct"))
    event = str(structure.get("event") or "").lower()
    sweep_type = str(sweep.get("type") or "").lower()
    structure_alignment = 1.0 if (event.endswith("_up") and direction > 0) or (event.endswith("_down") and direction < 0) else (
        -1.0 if (event.endswith("_up") and direction < 0) or (event.endswith("_down") and direction > 0) else 0.0)
    sweep_alignment = 1.0 if (sweep_type in ("bullish", "long") and direction > 0) or (
        sweep_type in ("bearish", "short") and direction < 0) else (
        -1.0 if (sweep_type in ("bullish", "long") and direction < 0) or (
            sweep_type in ("bearish", "short") and direction > 0) else 0.0)
    raw = {
        "intercept": 1.0, "score": _unit(signal.get("score"), 100),
        "riskReward": _unit(signal.get("riskReward"), 5),
        "atrPercent": _unit(signal.get("atrPercent"), 5),
        "relativeVolume": _unit(signal.get("relativeVolume"), 10),
        "rsi": _unit(signal.get("rsi"), 100), "adx": _unit(signal.get("adx"), 100),
        "direction": direction, "bias1d": _bias(signal.get("htf1dBias")),
        "bias4h": _bias(signal.get("htf4hBias")), "bias1h": _bias(signal.get("htf1hBias")),
        "regimeAlignment": direction * regime_sign,
        "htfAlignment": _unit(components.get("htfAlignment"), 20),
        "marketStructure": _unit(components.get("marketStructure"), 20),
        "liquiditySmc": _unit(components.get("liquiditySmc"), 20),
        "momentum": _unit(components.get("momentum"), 15),
        "volumeComponent": _unit(components.get("volume"), 10),
        "volatility": _unit(components.get("volatility"), 5),
        "riskRewardComponent": _unit(components.get("riskReward"), 10),
        "contextComponent": _unit(components.get("context"), 10),
        "structureAlignment": structure_alignment, "sweepAlignment": sweep_alignment,
        "displacement": 1.0 if signal.get("displacement") is True else 0.0,
        "fvgFresh": 1.0 if fvg.get("fresh") is True else 0.0,
        "orderBlockFresh": 1.0 if ob.get("fresh") is True else 0.0,
        "fundingRate": _clip(funding / 0.1, -1.0, 1.0) if funding is not None else 0.0,
        "fundingAvailable": 1.0 if funding is not None else 0.0,
        "fundingExtreme": 1.0 if signal.get("fundingExtreme") is True else 0.0,
        "openInterestAvailable": 1.0 if _number(signal.get("openInterest")) is not None else 0.0,
        "sessionAsia": 1.0 if signal.get("session") == "ASIA" else 0.0,
        "sessionLondon": 1.0 if signal.get("session") == "LONDON" else 0.0,
        "sessionNewYork": 1.0 if signal.get("session") == "NEW_YORK" else 0.0,
        "sessionOff": 1.0 if signal.get("session") == "OFF" else 0.0,
    }
    return [float(raw.get(name, 0.0)) for name in FEATURE_NAMES]


def _net_label(signal: dict) -> float | None:
    if signal.get("status") not in ("WIN", "LOSS"):
        return None
    return _number(signal.get("rMultipleNet"))


def _timestamp(signal: dict, key: str) -> int | None:
    value = signal.get(key)
    if isinstance(value, bool) or not isinstance(value, (int, float)) or value <= 0:
        return None
    return int(value)


def _dot(weights: list[float], x: list[float]) -> float:
    return sum(a * b for a, b in zip(weights, x))


def _sigmoid(value: float) -> float:
    return 1.0 / (1.0 + math.exp(-_clip(value, -30.0, 30.0)))


class OnlineModel:
    """Regularized logistic and linear SGD updated only after an outcome closes."""
    def __init__(self) -> None:
        self.expected_weights = [0.0] * len(FEATURE_NAMES)
        self.positive_weights = [0.0] * len(FEATURE_NAMES)
        self.samples = 0
        self.positive = 0
        self.negative = 0

    def update(self, x: list[float], net_r: float) -> None:
        target = _clip(net_r, -4.0, 4.0)
        label = 1.0 if net_r > 0 else 0.0
        self.positive += int(label == 1.0)
        self.negative += int(label == 0.0)
        self.samples += 1
        for _ in range(3):
            error = target - _dot(self.expected_weights, x)
            for i, value in enumerate(x):
                self.expected_weights[i] += 0.025 * (error * value - 0.002 * self.expected_weights[i])
            probability = _sigmoid(_dot(self.positive_weights, x))
            gradient = label - probability
            for i, value in enumerate(x):
                self.positive_weights[i] += 0.04 * (gradient * value - 0.002 * self.positive_weights[i])

    def ready(self) -> bool:
        return self.samples >= MIN_TRAIN_SAMPLES and self.positive >= MIN_CLASS_SAMPLES and self.negative >= MIN_CLASS_SAMPLES

    def predict(self, x: list[float]) -> tuple[float, float]:
        return _clip(_dot(self.expected_weights, x), -5.0, 5.0), _sigmoid(_dot(self.positive_weights, x))


def _decision(expected_r: float, probability: float, ready: bool) -> str:
    if not ready:
        return "ABSTAIN"
    if expected_r <= -0.15 and probability <= 0.42:
        return "VETO"
    if expected_r >= 0.10 and probability >= 0.55:
        return "PASS"
    return "ABSTAIN"


def _metrics(rows: list[dict]) -> dict:
    if not rows:
        return {"trades": 0, "wins": 0, "winRate": None, "expectancyNetR": None,
                "profitFactorNet": None, "maxDrawdownR": None}
    values = [float(r["netR"]) for r in sorted(rows, key=lambda x: (x.get("closedAt") or 0, x.get("signalId") or ""))]
    profit = sum(x for x in values if x > 0)
    loss = -sum(x for x in values if x < 0)
    equity = peak = max_drawdown = 0.0
    for value in values:
        equity += value
        peak = max(peak, equity)
        max_drawdown = max(max_drawdown, peak - equity)
    probabilities = [min(1.0, max(0.0, float(r["pNetPositive"])))
                     for r in rows if isinstance(r.get("pNetPositive"), (int, float))]
    brier = None
    calibration_gap = None
    if len(probabilities) == len(values) and probabilities:
        brier = round(sum((p - (1.0 if r["netR"] > 0 else 0.0)) ** 2
                          for p, r in zip(probabilities, rows)) / len(probabilities), 4)
        calibration_gap = round(abs(sum(probabilities) / len(probabilities)
                                    - sum(1 for x in values if x > 0) / len(values)), 4)
    mae = round(sum(abs(float(r["expectedNetR"]) - float(r["netR"]))
                    for r in rows if isinstance(r.get("expectedNetR"), (int, float)))
                / len(values), 4) if len(values) and all(isinstance(r.get("expectedNetR"), (int, float)) for r in rows) else None
    return {
        "trades": len(values), "wins": sum(1 for x in values if x > 0),
        "winRate": round(sum(1 for x in values if x > 0) / len(values), 4),
        "expectancyNetR": round(sum(values) / len(values), 4),
        "profitFactorNet": round(profit / loss, 4) if loss else (None if not profit else "inf"),
        "maxDrawdownR": round(max_drawdown, 4),
        "brierScore": brier,
        "absoluteCalibrationGap": calibration_gap,
        "expectedNetRMeanAbsoluteError": mae,
    }


def walk_forward(signals: list[dict]) -> dict:
    """Replay decisions in time order; only labels closed strictly before each decision are trained."""
    source = [s for s in signals if isinstance(s, dict) and _timestamp(s, "generatedAt") is not None]
    source.sort(key=lambda s: (_timestamp(s, "generatedAt") or 0, str(s.get("id") or "")))
    labels = [s for s in source if _net_label(s) is not None and _timestamp(s, "closedAt") is not None]
    labels.sort(key=lambda s: (_timestamp(s, "closedAt") or 0, str(s.get("id") or "")))
    model = OnlineModel()
    cursor = 0
    trained_ids: set[str] = set()
    predictions = []
    for signal in source:
        decision_at = _timestamp(signal, "generatedAt") or 0
        own_id = str(signal.get("id") or "")
        while cursor < len(labels) and (_timestamp(labels[cursor], "closedAt") or 0) < decision_at:
            row = labels[cursor]
            cursor += 1
            # Even a resolved outcome is unavailable to decisions preceding its original signal.
            if (_timestamp(row, "generatedAt") or 0) >= decision_at:
                continue
            row_id = str(row.get("id") or "")
            if row_id and (row_id == own_id or row_id in trained_ids):
                continue
            model.update(extract_features(row), _net_label(row) or 0.0)
            if row_id:
                trained_ids.add(row_id)
        expected_r, probability = model.predict(extract_features(signal))
        ready = model.ready()
        prediction = {
            "signalId": own_id, "symbol": str(signal.get("symbol") or "")[:24],
            "generatedAt": decision_at, "statusAtReport": str(signal.get("status") or "")[:24],
            "trainingSamples": model.samples, "trainingPositive": model.positive,
            "trainingNegative": model.negative, "ready": ready,
            "expectedNetR": round(expected_r, 4), "pNetPositive": round(probability, 4),
            "decision": _decision(expected_r, probability, ready),
        }
        result = _net_label(signal)
        closed_at = _timestamp(signal, "closedAt")
        if result is not None and closed_at is not None:
            prediction["netR"] = round(result, 4)
            prediction["closedAt"] = closed_at
        predictions.append(prediction)

    evaluable = [p for p in predictions if "netR" in p and p.get("ready")]
    kept = [p for p in evaluable if p["decision"] != "VETO"]
    vetoed = [p for p in evaluable if p["decision"] == "VETO"]
    rows = [{"signalId": p["signalId"], "netR": p["netR"], "closedAt": p["closedAt"],
              "expectedNetR": p["expectedNetR"], "pNetPositive": p["pNetPositive"],
              "decision": p["decision"]} for p in evaluable]
    filtered_rows = [r for r in rows if r["decision"] != "VETO"]
    return {
        "method": "strict-closed-outcome chronological online walk-forward",
        "minimumTrainingSamples": MIN_TRAIN_SAMPLES, "featureCount": len(FEATURE_NAMES),
        "signalsSeen": len(source), "resolvedWithNetOutcome": len(labels),
        "signalsWithWalkForwardPrediction": sum(1 for p in predictions if p.get("ready")),
        "evaluableOutOfSampleTrades": len(rows), "baseline": _metrics(rows),
        "carmShadowFilter": _metrics(filtered_rows), "vetoedOutOfSampleTrades": len(vetoed),
        "vetoedWinners": sum(1 for p in vetoed if p["netR"] > 0),
        "vetoedLosers": sum(1 for p in vetoed if p["netR"] <= 0),
        "vetoedNetR": round(sum(p["netR"] for p in vetoed), 4),
        "retainedOutOfSampleTrades": len(kept),
        "retentionRate": round(len(kept) / len(evaluable), 4) if evaluable else None,
        "note": ("Shadow only: VETO is measured counterfactually; no historical or live signal is changed. "
                 "Only resolved labels with rMultipleNet and closedAt are used."),
        "predictions": predictions[-MAX_PREDICTIONS:],
    }


def _month(now_ms: int) -> str:
    return dt.datetime.fromtimestamp(now_ms / 1000, dt.timezone.utc).strftime("%Y-%m")


def _budget_state(state: dict, now_ms: int) -> dict:
    month = _month(now_ms)
    ledger = state.get("budgetLedger") if isinstance(state.get("budgetLedger"), dict) else {}
    current = ledger.get(month) if isinstance(ledger.get(month), dict) else {
        "month": month, "requests": 0, "reservedUsd": 0.0, "estimatedUsd": 0.0, "lastRequestAt": None}
    current.update(limitUsd=5.0, reserveCeilingUsd=4.0, reservePerCallUsd=0.04,
                   maxCalls=100, model="gemini-3.5-flash", groundingEnabled=False)
    ledger[month] = current
    for old in sorted(ledger)[:-12]:
        ledger.pop(old, None)
    state["budgetLedger"] = ledger
    state["budget"] = current
    return current


def run(now_ms: int | None = None, log=print) -> dict:
    now = now_ms or int(time.time() * 1000)
    current = persist.load_json(FILE, None)
    if not isinstance(current, dict) or current.get("version") != VERSION:
        current = {"version": VERSION, "startedAt": now, "budgetLedger": {}, "research": []}
    payload = persist.load_json("signals.json", {})
    signals = payload.get("signals") if isinstance(payload, dict) else []
    if not isinstance(signals, list):
        signals = []
    report = walk_forward(signals)
    current.update(version=VERSION, generatedAt=now, engine="CARM-local-online-v1", status="shadow",
                   report={k: v for k, v in report.items() if k != "predictions"},
                   predictions=report.get("predictions", [])[-MAX_PREDICTIONS:])
    current["budget"] = _budget_state(current, now)
    persist.write_data_file(FILE, current)
    log("carm: walk-forward updated | signals={} | net outcomes={} | OOS={} | model calls this month={}".format(
        report["signalsSeen"], report["resolvedWithNetOutcome"], report["evaluableOutOfSampleTrades"],
        current["budget"].get("requests", 0)))
    return current


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description="CARM walk-forward shadow model")
    parser.add_argument("--backtest", action="store_true", help="recompute the historical walk-forward report")
    parser.add_argument("--research-factors", action="store_true",
                        help="explicitly request one budget-limited Vertex AI factor research call")
    args = parser.parse_args(argv)
    if args.research_factors:
        from . import carm_research
        now = int(time.time() * 1000)
        state = persist.load_json(FILE, None)
        if not isinstance(state, dict) or state.get("version") != VERSION:
            state = {"version": VERSION, "startedAt": now, "budgetLedger": {}, "research": []}
        payload = persist.load_json("signals.json", {})
        signals = payload.get("signals") if isinstance(payload, dict) else []
        result = carm_research.run(state, signals if isinstance(signals, list) else [], now_ms=now)
        print("carm factor research: {}".format(result.get("status")))
        return 0 if result.get("status") != "error" else 1
    run()
    return 0


if __name__ == "__main__":
    sys.exit(main())
