"""Adaptive AI parameter experiment for the 4H trend strategy.

The reference strategy is never modified. The model's proposal is applied only to
the NEXT 4H candle and runs in a separate paper portfolio with the same risk,
fees, slippage, leverage and funding assumptions. Invalid proposals are ignored.
"""
from __future__ import annotations

import math

from .indicators import atr

H4_MS = 14_400_000
FUNDING_PERIOD_MS = 8 * 3_600_000
EMA_CANDIDATES = (100, 150, 175, 200, 250, 300)
VOLUME_LOOKBACK_CANDIDATES = (10, 15, 20, 30, 40)

PARAMETER_KEYS = (
    "channelBars", "trailBars", "stopAtr", "trendEma",
    "volumeLookback", "volumeMultiple", "maxFundingRate",
)


def baseline_parameters(trend: dict) -> dict:
    """Return only strategy knobs the AI experiment is allowed to vary."""
    raw = trend.get("params") or {}
    defaults = {
        "channelBars": 20, "trailBars": 10, "stopAtr": 2.0, "trendEma": 200,
        "volumeLookback": 20, "volumeMultiple": 2.0, "maxFundingRate": 0.0003,
    }
    return {key: raw.get(key, default) for key, default in defaults.items()}


def _finite_number(value) -> bool:
    return (
        isinstance(value, (int, float)) and not isinstance(value, bool)
        and math.isfinite(float(value))
    )


def parse_proposal(value, baseline: dict | None = None) -> dict | None:
    """Strictly validate the model proposal; never clamp unsafe/invalid output."""
    if not isinstance(value, dict):
        return None
    raw = value.get("parameters")
    if not isinstance(raw, dict):
        return None
    channel = raw.get("channelBars")
    trail = raw.get("trailBars")
    trend_ema = raw.get("trendEma")
    volume_lookback = raw.get("volumeLookback")
    stop_atr = raw.get("stopAtr")
    volume_multiple = raw.get("volumeMultiple")
    funding_limit = raw.get("maxFundingRate")
    if type(channel) is not int or not 10 <= channel <= 40:
        return None
    if type(trail) is not int or not 4 <= trail <= 30 or trail > channel:
        return None
    if type(trend_ema) is not int or trend_ema not in EMA_CANDIDATES:
        return None
    if type(volume_lookback) is not int or volume_lookback not in VOLUME_LOOKBACK_CANDIDATES:
        return None
    if not _finite_number(stop_atr) or not 1.0 <= float(stop_atr) <= 3.0:
        return None
    if not _finite_number(volume_multiple) or not 0.8 <= float(volume_multiple) <= 2.5:
        return None
    if not _finite_number(funding_limit) or not 0.0001 <= float(funding_limit) <= 0.0006:
        return None
    regime = value.get("regime")
    if regime not in {"trend", "range", "high_volatility", "uncertain"}:
        return None
    confidence = value.get("confidence")
    if type(confidence) is not int or not 0 <= confidence <= 100:
        return None
    rationale = value.get("reason")
    if not isinstance(rationale, str):
        return None
    rationale = " ".join(rationale.split())[:400]
    return {
        "regime": regime,
        "confidence": confidence,
        "reason": rationale,
        "parameters": {
            "channelBars": channel,
            "trailBars": trail,
            "stopAtr": round(float(stop_atr), 4),
            "trendEma": trend_ema,
            "volumeLookback": volume_lookback,
            "volumeMultiple": round(float(volume_multiple), 4),
            "maxFundingRate": round(float(funding_limit), 7),
        },
    }


def _new_book(trend: dict, now: int, bar_close: int, mode: str) -> dict:
    params = trend.get("params") or {}
    capital = float(params.get("startCapital") or 500.0)
    return {
        "version": 1, "mode": mode, "startedAt": now,
        "startCapital": capital, "equity": capital,
        "currentParams": baseline_parameters(trend),
        "positions": [], "pending": [], "trades": [],
        "equityCurve": [{"t": int(bar_close or now), "equity": capital}],
        "skipped": 0, "stats": {},
        "lastRun": {"at": now, "status": "initialized", "reason": "No historical trades are backfilled."},
    }


def _execution_snapshot(trend: dict) -> dict:
    params = trend.get("params") or {}
    defaults = {
        "symbols": ["BTCUSDT"], "trendSymbol": "BTCUSDT", "atrPeriod": 14,
        "riskPct": 1.0, "maxPositions": 5, "maxLeverage": 5.0,
        "startCapital": 500.0, "takerFeePct": 0.05, "slippagePct": 0.025,
    }
    out = {}
    for key, default in defaults.items():
        value = params.get(key, default)
        out[key] = list(value) if key == "symbols" and isinstance(value, list) else value
    return out


def _new_portfolio(trend: dict, now: int, bar_close: int) -> dict:
    pf = _new_book(trend, now, bar_close, "adaptive-parameters-paper")
    pf["version"] = 1
    pf["lastProcessedBar"] = int(bar_close or 0)
    pf["referenceParameters"] = baseline_parameters(trend)
    pf["lockedExecution"] = _execution_snapshot(trend)
    pf["referencePortfolio"] = _new_book(trend, now, bar_close, "reference-parameters-paper")
    return pf


def _accrue_funding(pos: dict, rate, until_ms: int) -> None:
    if not _finite_number(rate):
        return
    t = (int(pos.get("lastFundingTs", pos["entryTime"])) // FUNDING_PERIOD_MS + 1) * FUNDING_PERIOD_MS
    while t <= until_ms:
        side = 1 if pos["side"] == "LONG" else -1
        pos["fundingPaid"] = float(pos.get("fundingPaid", 0.0)) + side * float(rate) * pos["qty"] * pos["entryPrice"]
        pos["lastFundingTs"] = t
        t += FUNDING_PERIOD_MS


def _close_position(pf: dict, pos: dict, price: float, exit_time: int, reason: str,
                    trend_params: dict, funding_rate) -> None:
    _accrue_funding(pos, funding_rate, exit_time)
    side = 1 if pos["side"] == "LONG" else -1
    r_gross = side * (price - pos["entryPrice"]) / pos["riskPerUnit"]
    costs_pct = 2 * (
        float(trend_params.get("takerFeePct", 0.05))
        + float(trend_params.get("slippagePct", 0.025))
    ) / 100.0
    r_costs = costs_pct * pos["entryPrice"] / pos["riskPerUnit"]
    pnl = pos["stake"] * (r_gross - r_costs) - float(pos.get("fundingPaid", 0.0))
    pf["equity"] = round(float(pf["equity"]) + pnl, 8)
    pf["positions"].remove(pos)
    pf["trades"].append({
        "id": pos["id"], "symbol": pos["symbol"], "side": pos["side"],
        "entryTime": pos["entryTime"], "entryPrice": pos["entryPrice"],
        "exitTime": exit_time, "exitPrice": price, "exitReason": reason,
        "stop": pos["stop"], "stake": round(pos["stake"], 6),
        "rGross": round(r_gross, 4), "rCosts": round(r_costs, 4),
        "fundingPaid": round(float(pos.get("fundingPaid", 0.0)), 6),
        "rNet": round(pnl / pos["stake"], 4) if pos["stake"] else 0.0,
        "pnl": round(pnl, 6), "equityAfter": round(pf["equity"], 6),
        "parameters": dict(pos["parameters"]),
    })
    pf["trades"] = pf["trades"][-2000:]


def _fill_pending(pf: dict, symbol: str, candle: list, params: dict, allow_entry: bool = True) -> None:
    """Fill only at the exact next candle open; expire missed entries instead of backdating."""
    open_time, open_price = int(candle[0]), float(candle[1])
    for pending in [p for p in pf["pending"] if p["symbol"] == symbol]:
        if int(pending["entryTime"]) != open_time:
            if int(pending["entryTime"]) < open_time:
                pf["pending"].remove(pending)
                pf["skipped"] = int(pf.get("skipped", 0)) + 1
            continue
        if not allow_entry:
            pf["pending"].remove(pending)
            pf["skipped"] = int(pf.get("skipped", 0)) + 1
            continue
        pf["pending"].remove(pending)
        side = 1 if pending["side"] == "LONG" else -1
        risk = float(pending["riskPerUnit"])
        stake = float(pending["stake"])
        if not math.isfinite(risk) or risk <= 0 or not math.isfinite(open_price) or open_price <= 0:
            pf["skipped"] = int(pf.get("skipped", 0)) + 1
            continue
        qty = stake / risk
        notional = qty * open_price
        exposure = sum(float(p.get("notional", 0.0)) for p in pf["positions"])
        if notional + exposure > float(params.get("maxLeverage", 5.0)) * float(pf["equity"]):
            pf["skipped"] = int(pf.get("skipped", 0)) + 1
            continue
        pf["positions"].append({
            "id": pending["id"], "symbol": symbol, "side": pending["side"],
            "entryTime": open_time, "entryPrice": open_price,
            "stop": open_price - side * risk, "riskPerUnit": risk,
            "stake": stake, "qty": qty, "notional": notional,
            "trailBars": int(pending["parameters"]["trailBars"]),
            "parameters": dict(pending["parameters"]),
            "fundingPaid": 0.0, "lastFundingTs": open_time,
            "markPrice": open_price, "markR": 0.0,
        })


def _manage_position(pf: dict, symbol: str, candle: list, prior_rows: list,
                     rate, trend_params: dict) -> bool:
    """Manage one open position. Return True if it exited on this candle."""
    pos = next((p for p in pf["positions"] if p["symbol"] == symbol), None)
    if pos is None or int(candle[0]) < int(pos["entryTime"]):
        return False
    side = 1 if pos["side"] == "LONG" else -1
    open_time, open_price, high, low, close = int(candle[0]), *[float(x) for x in candle[1:5]]
    exit_price, reason = None, None
    if (low <= pos["stop"]) if side > 0 else (high >= pos["stop"]):
        gapped = (open_price <= pos["stop"]) if side > 0 else (open_price >= pos["stop"])
        exit_price, reason = (open_price if gapped and open_time > pos["entryTime"] else pos["stop"]), "STOP"
    elif open_time > pos["entryTime"] and len(prior_rows) >= int(pos["trailBars"]):
        window = prior_rows[-int(pos["trailBars"]):]
        level = min(float(c[3]) for c in window) if side > 0 else max(float(c[2]) for c in window)
        if (close < level) if side > 0 else (close > level):
            exit_price, reason = close, "TRAIL"
    if exit_price is not None:
        _close_position(pf, pos, float(exit_price), open_time + H4_MS, reason, trend_params, rate)
        return True
    _accrue_funding(pos, rate, open_time + H4_MS)
    pos["markPrice"] = close
    pos["markR"] = round(side * (close - pos["entryPrice"]) / pos["riskPerUnit"], 4)
    return False


def _evaluate_entry(pf: dict, trend: dict, symbol: str, candle: list,
                    prior_rows: list, proposal: dict, bar_close: int) -> None:
    watch = trend.get("watch") or {}
    w = watch.get(symbol) or {}
    trend_params = trend.get("params") or {}
    p = proposal.get("parameters") if isinstance(proposal, dict) else None
    if not isinstance(p, dict):
        return
    if any(x["symbol"] == symbol for x in pf["positions"] + pf["pending"]):
        return
    if len(pf["positions"]) + len(pf["pending"]) >= int(trend_params.get("maxPositions", 5)):
        pf["skipped"] = int(pf.get("skipped", 0)) + 1
        return
    channel = int(p["channelBars"])
    if len(prior_rows) < channel:
        return
    open_time, open_price, high, low, close = int(candle[0]), *[float(x) for x in candle[1:5]]
    window = prior_rows[-channel:]
    upper, lower = max(float(c[2]) for c in window), min(float(c[3]) for c in window)
    side = 1 if close > upper else (-1 if close < lower else 0)
    if side == 0:
        return
    candles = prior_rows + [candle]
    highs, lows, closes = ([float(c[i]) for c in candles] for i in (2, 3, 4))
    atr_series = atr(highs, lows, closes, int(trend_params.get("atrPeriod", 14)))
    atr_value = atr_series[-1] if atr_series else None
    if not _finite_number(atr_value) or float(atr_value) <= 0:
        return
    trend_symbol = trend_params.get("trendSymbol")
    trend_watch = watch.get(trend_symbol) or {}
    trend_close = trend_watch.get("trendClose")
    ema_values = trend_watch.get("trendEmaCandidates") or {}
    trend_ema = ema_values.get(str(p["trendEma"]))
    if trend_ema is None and int(p["trendEma"]) == int(trend_params.get("trendEma", 200)):
        trend_ema = trend_watch.get("trendEma")
    if not _finite_number(trend_close) or not _finite_number(trend_ema) or side * (float(trend_close) - float(trend_ema)) <= 0:
        return
    volume_values = w.get("volumeLookbackCandidates") or {}
    rel_volume = volume_values.get(str(p["volumeLookback"]))
    if rel_volume is None and int(p["volumeLookback"]) == int(trend_params.get("volumeLookback", 20)):
        rel_volume = w.get("relVolume")
    if not _finite_number(rel_volume) or float(rel_volume) <= float(p["volumeMultiple"]):
        return
    rate = w.get("fundingRate")
    if _finite_number(rate) and side * float(rate) >= float(p["maxFundingRate"]):
        return
    risk = float(p["stopAtr"]) * float(atr_value)
    stake = float(pf["equity"]) * float(trend_params.get("riskPct", 1.0)) / 100.0
    if risk <= 0 or stake <= 0:
        return
    side_name = "LONG" if side > 0 else "SHORT"
    pf["pending"].append({
        "id": f"AI-PARAM-{symbol}-{bar_close}", "symbol": symbol, "side": side_name,
        "signalClose": bar_close, "entryTime": bar_close, "riskPerUnit": risk,
        "stake": stake, "parameters": dict(p),
    })


def _portfolio_stats(pf: dict) -> dict:
    trades = pf.get("trades") or []
    rs = [float(t["rNet"]) for t in trades if _finite_number(t.get("rNet"))]
    latent = sum(float(p["stake"]) * float(p.get("markR", 0.0)) - float(p.get("fundingPaid", 0.0))
                 for p in pf.get("positions") or [])
    marked = float(pf.get("equity", 0.0)) + latent
    peak, max_dd = float(pf.get("startCapital", 500.0)), 0.0
    for point in pf.get("equityCurve") or []:
        value = float(point.get("equity", peak))
        peak = max(peak, value)
        if peak > 0:
            max_dd = max(max_dd, 1 - value / peak)
    if peak > 0:
        max_dd = max(max_dd, 1 - marked / peak)
    return {
        "trades": len(rs), "wins": sum(1 for x in rs if x > 0),
        "winRate": round(sum(1 for x in rs if x > 0) / len(rs), 4) if rs else None,
        "avgR": round(sum(rs) / len(rs), 4) if rs else None,
        "totalR": round(sum(rs), 4),
        "realizedPnl": round(float(pf.get("equity", 0.0)) - float(pf.get("startCapital", 500.0)), 6),
        "equityMarked": round(marked, 6),
        "returnPct": round(100 * (marked / float(pf.get("startCapital", 500.0)) - 1), 4),
        "maxDrawdownPct": round(100 * max_dd, 4),
        "openPositions": len(pf.get("positions") or []),
        "pending": len(pf.get("pending") or []),
        "skipped": int(pf.get("skipped", 0)),
    }


def _comparison(adaptive: dict, reference: dict) -> dict:
    a = adaptive.get("stats") or {}
    r = reference.get("stats") or {}
    adaptive_return = float(a.get("returnPct", 0.0))
    reference_return = float(r.get("returnPct", 0.0))
    return {
        "sameStartCapital": float(adaptive.get("startCapital", 500.0)) == float(reference.get("startCapital", 500.0)),
        "adaptiveReturnPct": adaptive_return,
        "referenceReturnPct": reference_return,
        "returnDeltaPct": round(adaptive_return - reference_return, 4),
        "adaptiveTrades": int(a.get("trades", 0)),
        "referenceTrades": int(r.get("trades", 0)),
        "adaptiveMaxDrawdownPct": float(a.get("maxDrawdownPct", 0.0)),
        "referenceMaxDrawdownPct": float(r.get("maxDrawdownPct", 0.0)),
    }


def experiment_context(pf: dict | None, trend: dict) -> dict:
    """Compact realized information given to the model for its next parameter choice."""
    baseline = baseline_parameters(trend)
    tstats = trend.get("stats") or {}
    if not isinstance(pf, dict):
        pf_stats = {"trades": 0, "equityMarked": float((trend.get("params") or {}).get("startCapital") or 500),
                    "returnPct": 0.0, "maxDrawdownPct": 0.0, "openPositions": 0}
        recent = []
        current = baseline
    else:
        pf_stats = dict(pf.get("stats") or {})
        recent = [{
            "symbol": t.get("symbol"), "side": t.get("side"), "rNet": t.get("rNet"),
            "exitReason": t.get("exitReason"), "parameters": t.get("parameters"),
        } for t in (pf.get("trades") or [])[-8:]]
        current = pf.get("currentParams") or baseline
    return {
        "referenceParameters": dict((pf or {}).get("referenceParameters") or baseline),
        "referenceResults": {
            k: tstats.get(k) for k in ("trades", "winRate", "avgR", "returnPct", "maxDrawdownPct", "equityMarked")
            if k in tstats
        },
        "adaptivePaperResults": {
            k: pf_stats.get(k) for k in ("trades", "winRate", "avgR", "returnPct", "maxDrawdownPct", "equityMarked", "openPositions")
            if k in pf_stats
        },
        "forwardReferenceResults": ((pf or {}).get("referencePortfolio") or {}).get("stats") or {},
        "forwardComparison": (pf or {}).get("comparison") or {},
        "lastAppliedParameters": current,
        "lastEightAdaptiveTrades": recent,
        "riskAndExecutionLocked": {
            "riskPct": float(((pf or {}).get("lockedExecution") or _execution_snapshot(trend)).get("riskPct", 1.0)),
            "maxPositions": int(((pf or {}).get("lockedExecution") or _execution_snapshot(trend)).get("maxPositions", 5)),
            "maxLeverage": float(((pf or {}).get("lockedExecution") or _execution_snapshot(trend)).get("maxLeverage", 5.0)),
            "takerFeePctPerSide": float(((pf or {}).get("lockedExecution") or _execution_snapshot(trend)).get("takerFeePct", 0.05)),
            "slippagePctPerSide": float(((pf or {}).get("lockedExecution") or _execution_snapshot(trend)).get("slippagePct", 0.025)),
        },
    }


def advance(state: dict | None, trend: dict, analyses: list, now: int, bar_close: int) -> dict:
    """Advance the independent paper experiment once per newly closed 4H bar.

    The recommendation stored at close T is used only on the candle that opens
    at T and closes at T+4h. If a bar was missed, no new signal is opened on a
    stale recommendation; existing positions are still managed on available bars.
    """
    if not isinstance(state, dict) or state.get("version") != 1:
        return _new_portfolio(trend, now, bar_close)
    pf = state
    watch = trend.get("watch") or {}
    baseline = dict(pf.get("referenceParameters") or baseline_parameters(trend))
    if not isinstance(pf.get("referenceParameters"), dict):
        pf["referenceParameters"] = dict(baseline)
    locked_execution = dict(pf.get("lockedExecution") or _execution_snapshot(trend))
    if not isinstance(pf.get("lockedExecution"), dict):
        pf["lockedExecution"] = dict(locked_execution)
    # Strategy knobs are frozen at experiment start for the reference book;
    # all risk/execution settings are frozen too. Only the adaptive proposal varies.
    params = {**locked_execution, **baseline}
    simulation_trend = {"params": params, "watch": watch}
    reference = pf.get("referencePortfolio")
    if not isinstance(reference, dict) or reference.get("mode") != "reference-parameters-paper":
        reference = _new_book(trend, int(pf.get("startedAt") or now), int(pf.get("lastProcessedBar") or bar_close),
                              "reference-parameters-paper")
        pf["referencePortfolio"] = reference
    if not bar_close or not watch:
        pf["stats"] = _portfolio_stats(pf)
        reference["stats"] = _portfolio_stats(reference)
        pf["comparison"] = _comparison(pf, reference)
        return pf
    rows_by_symbol: dict[str, list] = {}
    close_bars = set()
    for symbol, w in watch.items():
        rows = []
        for candle in w.get("candles") or []:
            if not isinstance(candle, (list, tuple)) or len(candle) < 5:
                continue
            if not all(_finite_number(x) for x in candle[:5]):
                continue
            open_time = int(candle[0])
            if open_time + H4_MS <= bar_close:
                rows.append(list(candle[:5]))
                close_bars.add(open_time + H4_MS)
        rows.sort(key=lambda c: c[0])
        rows_by_symbol[symbol] = rows
    last_processed = int(pf.get("lastProcessedBar") or bar_close)
    events = sorted(x for x in close_bars if last_processed < x <= bar_close)
    by_bar = {int(a.get("barClose", 0)): a for a in analyses if isinstance(a, dict)}
    last_known = last_processed
    target_params = dict(pf.get("currentParams") or baseline_parameters(trend))
    for closebar in events:
        is_latest = closebar == bar_close
        contiguous = closebar - last_known == H4_MS
        for symbol in params.get("symbols") or list(rows_by_symbol):
            rows = rows_by_symbol.get(symbol) or []
            row = next((c for c in rows if c[0] + H4_MS == closebar), None)
            if row is None:
                continue
            prior_rows = [c for c in rows if c[0] < row[0]]
            w = watch.get(symbol) or {}
            prior_analysis = by_bar.get(closebar - H4_MS) if is_latest and contiguous else None
            proposal = (prior_analysis or {}).get("strategyProposal")
            candidate = proposal.get("parameters") if isinstance(proposal, dict) else None
            # Invalid AI output falls back to fixed reference parameters; never skip the
            # baseline side of the A/B experiment because of a malformed answer.
            effective = proposal if isinstance(candidate, dict) else {
                "regime": "uncertain", "confidence": 0, "reason": "Repli sur les paramètres de référence.",
                "parameters": baseline,
            }
            # Entries should already have been filled from the live candle on the prior run.
            # If that exact open was missed, expire it instead of fabricating a historical fill.
            _fill_pending(pf, symbol, row, params, allow_entry=False)
            exited = _manage_position(pf, symbol, row, prior_rows, w.get("fundingRate"), params)
            if is_latest and contiguous and not exited:
                _evaluate_entry(pf, simulation_trend, symbol, row, prior_rows, effective, closebar)
                target_params = dict(effective["parameters"])

            # Fair forward comparison: same start time, risk, data, costs and execution rules,
            # but the reference book always uses the unchanged non-AI parameters.
            _fill_pending(reference, symbol, row, params, allow_entry=False)
            ref_exited = _manage_position(reference, symbol, row, prior_rows, w.get("fundingRate"), params)
            if is_latest and contiguous and not ref_exited:
                _evaluate_entry(reference, simulation_trend, symbol, row, prior_rows,
                                {"parameters": baseline}, closebar)
        last_known = closebar
        pf["lastProcessedBar"] = closebar
        marked = float(pf.get("equity", 0.0)) + sum(
            float(p["stake"]) * float(p.get("markR", 0.0)) - float(p.get("fundingPaid", 0.0))
            for p in pf.get("positions") or []
        )
        pf.setdefault("equityCurve", []).append({"t": closebar, "equity": round(marked, 6)})
        pf["equityCurve"] = pf["equityCurve"][-2000:]
        ref_marked = float(reference.get("equity", 0.0)) + sum(
            float(p["stake"]) * float(p.get("markR", 0.0)) - float(p.get("fundingPaid", 0.0))
            for p in reference.get("positions") or []
        )
        reference.setdefault("equityCurve", []).append({"t": closebar, "equity": round(ref_marked, 6)})
        reference["equityCurve"] = reference["equityCurve"][-2000:]
    # A pending trade generated by the latest closed candle is filled only at
    # the exact next candle open, already present in the watch snapshot as live.
    for symbol, w in watch.items():
        live = next((c for c in (w.get("candles") or []) if isinstance(c, (list, tuple))
                     and len(c) >= 5 and int(c[0]) == int(bar_close)), None)
        if live is not None:
            _fill_pending(pf, symbol, list(live[:5]), params)
            _fill_pending(reference, symbol, list(live[:5]), params)
    pf["currentParams"] = target_params
    reference["currentParams"] = dict(baseline)
    pf["stats"] = _portfolio_stats(pf)
    reference["stats"] = _portfolio_stats(reference)
    pf["comparison"] = _comparison(pf, reference)
    pf["lastRun"] = {"at": now, "status": "ok", "processedBars": len(events),
                     "barClose": int(bar_close), "mode": "forward-only paper"}
    reference["lastRun"] = {"at": now, "status": "ok", "processedBars": len(events),
                            "barClose": int(bar_close), "mode": "fixed reference / forward-only paper"}
    return pf
