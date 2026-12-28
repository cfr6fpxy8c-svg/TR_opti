"""Analyste IA -- shadow test: Gemini (Vertex AI) with Google Search, never alters a trade.

Once per closed 4H candle the model receives only technical facts (prices, channels, volume, funding,
BTC trend and breakouts) and returns, per crypto, a 24h direction with P(up) and GO / NO_GO on each
breakout, plus an independent paper-trade decision. Google Search is deliberately disabled: the model
must not invent macro/news/sentiment facts. The dedicated AI paper portfolio starts fresh at €500 in
state version 2 and is budget-capped. Direction forecasts are scored against the close 24h later; breakout
decisions are scored against the shadow trade of the same breakout (scanner/trend4h.py).
"""
from __future__ import annotations

import argparse
import datetime
import json
import os
import re
import sys
import time
import urllib.error
import urllib.request

from . import ai_parameter_lab, persist, trend4h
from .config import Config
from .indicators import atr, ema, last_valid, rsi
from .network_security import NoRedirects

FILE = "ai-analyst.json"
STATE_VERSION = 2
H4_MS = trend4h.H4_MS
MAX_ANALYSES = 1200
COMPACT_AFTER_MS = 7 * 24 * 3_600_000
MAX_RESPONSE_BYTES = 2 * 1024 * 1024
PROJECT_RE = re.compile(r"^[a-z][a-z0-9-]{4,28}[a-z0-9]$")
MODEL_RE = re.compile(r"^[a-z0-9][a-z0-9.\-]{1,62}$")
LOCATION_RE = re.compile(r"^(global|[a-z]+-[a-z]+[0-9])$")
DIRECTIONS = {"UP", "DOWN", "NEUTRAL"}
DECISIONS = {"GO", "NO_GO"}
ACTIONS = {"LONG", "SHORT", "NONE"}
MIN_STOP_ATR, MAX_STOP_ATR = 0.5, 5.0
ENTRY_EXPIRY_MS = 12 * 3_600_000
MAX_PORTFOLIO_TRADES = 2000

SYSTEM = """You are an independent quantitative crypto trader managing a paper portfolio alongside a rules-based 4H trend scanner.
Current time: {now} UTC. The 4H candle closing at {bar} UTC has just closed.
Use ONLY the technical facts passed in the JSON: closed 4H OHLC candles, ATR, EMAs, RSI, channel levels, volume and funding. This input does NOT contain verified current news, ETF flows, order-book data or macro releases. Do not invent such facts or imply you searched for them. The macro field must clearly state that this is technical-only analysis.
The system's reference breakout trade enters at the next 4H open in the breakout direction, uses an initial stop 2 x ATR(14), and exits when a 4H candle closes beyond the opposite 10-candle channel. You also run YOUR OWN independent discretionary paper portfolio, with the same 1% risk and 0.15% round-trip costs.
In addition, propose ONE set of strategy parameters for the NEXT 4H candle, for a separate forward-only paper experiment. This is not a request to simply say GO/NO_GO: you may adapt the channel length, trailing exit, ATR stop, BTC trend EMA, volume lookback/threshold and funding threshold to the technical regime. Use the reference results and the adaptive portfolio's closed-trade results as feedback, but do not claim that a small sample proves an edge. Prefer robust, explainable changes; keeping some or all parameters at baseline is valid when evidence is weak. Your parameter proposal is applied only to the next candle, never retroactively.
Allowed parameter bounds: channelBars integer 10-40; trailBars integer 4-30 and no greater than channelBars; stopAtr 1.0-3.0; trendEma exactly one of [100,150,175,200,250,300]; volumeLookback exactly one of [10,15,20,30,40]; volumeMultiple 0.8-2.5; maxFundingRate 0.0001-0.0006. These knobs are the only ones you may change. NEVER change riskPct (1%), maxPositions, maxLeverage, startCapital, taker fees or slippage. If market facts are incomplete, use regime "uncertain" and prefer baseline parameters. Regime labels: trend, range, high_volatility, uncertain.
You also run YOUR OWN independent paper portfolio with discretionary LONG/SHORT/NONE decisions for each asset. The trade enters at the first 4H candle open after your answer (cancel if the open is beyond its stop or target), risks 1% of capital and models 0.15% round-trip costs. It exits at its stop, target or maxHoldHours. The stop must be on the correct side, {min_atr}-{max_atr} x ATR from the current close. Choose NONE when no edge is evident. If an open position on an asset is listed in the facts, do not open another position on that asset.
Return ONLY one JSON object, without markdown, with this schema:
{{"macro": "<= 200 chars in French, technical-only disclosure; do not invent news",
  "strategyProposal": {{"regime": "trend" | "range" | "high_volatility" | "uncertain", "confidence": integer 0-100,
    "reason": "<= 400 chars in French", "parameters": {{"channelBars": integer 10-40, "trailBars": integer 4-30 and <= channelBars,
      "stopAtr": number 1.0-3.0, "trendEma": 100 | 150 | 175 | 200 | 250 | 300,
      "volumeLookback": 10 | 15 | 20 | 30 | 40, "volumeMultiple": number 0.8-2.5,
      "maxFundingRate": number 0.0001-0.0006}}}},
  "assets": {{"<SYMBOL>": {{"direction24h": "UP" | "DOWN" | "NEUTRAL", "probUp24h": integer 0-100,
     "reason": "<= 400 chars in French: explain only using technical facts", "risks": "<= 200 chars in French",
     "breakout": null | {{"decision": "GO" | "NO_GO", "probTarget": integer 0-100, "reason": "<= 300 chars in French"}},
     "trade": {{"action": "LONG" | "SHORT" | "NONE", "conviction": integer 0-100, "stop": number | null, "target": number | null,
                "maxHoldHours": integer 4-168, "reason": "<= 300 chars, in French"}}}}}}}}
Give an entry for every symbol in the facts. "breakout" must be null unless the facts show a breakout for that symbol.
probUp24h = probability that the close in 24h is above the current close. probTarget = probability that the system's breakout trade reaches +2R before its stop. Be calibrated: 50 means no edge. Do not present these estimates as validated win rates."""


class AnalystError(Exception):
    """The model call failed or returned something unusable; nothing is recorded for this bar."""


def _text(value, limit: int) -> str:
    return re.sub(r"\s+", " ", value).strip()[:limit] if isinstance(value, str) else ""


def _prob(value) -> int:
    if isinstance(value, bool) or not isinstance(value, (int, float)) or value != value:
        raise ValueError("probability must be a number")
    return int(round(min(100.0, max(0.0, float(value)))))


def _iso(ms: int) -> str:
    return datetime.datetime.fromtimestamp(ms / 1000, datetime.timezone.utc).strftime("%Y-%m-%d %H:%M")


def endpoint(project: str, location: str, model: str) -> str:
    if not PROJECT_RE.match(project or "") or not LOCATION_RE.match(location or "") or not MODEL_RE.match(model or ""):
        raise AnalystError("invalid project, location or model identifier")
    host = "aiplatform.googleapis.com" if location == "global" else f"{location}-aiplatform.googleapis.com"
    return f"https://{host}/v1/projects/{project}/locations/{location}/publishers/google/models/{model}:generateContent"


def _num(value) -> float | None:
    if isinstance(value, bool) or not isinstance(value, (int, float)) or value != value or value in (float("inf"), float("-inf")):
        return None
    return float(value)


def build_facts(trend: dict, bar_close: int, portfolio: dict | None = None, parameter_portfolio: dict | None = None) -> dict:
    """Our numbers at that close -- deliberately without the filters' take / reject verdict."""
    params = trend.get("params") or {}
    watch = trend.get("watch") or {}
    breakouts = {e["symbol"]: e for e in trend.get("evaluations") or []
                 if e.get("barClose") == bar_close and "close" in e}
    open_ai = {p["symbol"]: p for p in (portfolio or {}).get("positions") or []}
    assets, btc = {}, None
    for sym in params.get("symbols") or []:
        w = watch.get(sym)
        closed = [c for c in (w or {}).get("candles") or [] if c[0] + H4_MS <= bar_close]
        if len(closed) < 2:
            continue
        price = closed[-1][4]
        highs, lows, closes = [c[2] for c in closed], [c[3] for c in closed], [c[4] for c in closed]

        def change(n: int):
            return round(100 * (price / closed[-1 - n][4] - 1), 2) if len(closed) > n else None

        def rounded(value, digits=6):
            return round(value, digits) if value is not None else None

        atr_abs = last_valid(atr(highs, lows, closes, 14))
        assets[sym] = {
            "close": price, "change24hPct": change(6), "change7dPct": change(42),
            "atr14": rounded(atr_abs), "atrPct": round(100 * atr_abs / price, 2) if atr_abs else None,
            "ema20": rounded(last_valid(ema(closes, 20))), "ema50": rounded(last_valid(ema(closes, 50))),
            "rsi14": rounded(last_valid(rsi(closes, 14)), 1),
            "high10d": max(highs[-60:]), "low10d": min(lows[-60:]),
            "channel20High": w.get("channelHigh"), "channel20Low": w.get("channelLow"),
            "relVolumeLastCandle": w.get("relVolume"), "fundingRate8h": w.get("fundingRate"),
            "last12Candles4h_OHLC": [c[1:5] for c in closed[-12:]],
        }
        if sym in breakouts:
            e = breakouts[sym]
            assets[sym]["breakout"] = {"side": e["side"], "close": e["close"], "brokenLevel": e.get("channelLevel"),
                                       "relVolume": e.get("relVolume")}
        if sym in open_ai:
            p = open_ai[sym]
            assets[sym]["yourOpenPosition"] = {"side": p["side"], "entry": p["entryPrice"], "stop": p["stop"],
                                                "target": p.get("target"), "exitByUtc": _iso(p["exitBy"])}
        if btc is None and w.get("trendEma"):
            btc = {"symbol": params.get("trendSymbol"), "close": w.get("trendClose"), "ema200_4h": w["trendEma"],
                   "emaCandidates4h": w.get("trendEmaCandidates") or {}}
    return {
        "barCloseUtc": _iso(bar_close), "assets": assets, "trend": btc,
        "strategyBaseline": dict((parameter_portfolio or {}).get("referenceParameters")
                                  or ai_parameter_lab.baseline_parameters(trend)),
        "parameterExperiment": ai_parameter_lab.experiment_context(parameter_portfolio, trend),
    }


def _trade_view(t, fact: dict) -> dict | None:
    """The model's own trade idea, kept only if its levels make sense at the current close."""
    if not isinstance(t, dict) or t.get("action") not in ACTIONS:
        return None
    view = {"action": t["action"], "conviction": _prob(t.get("conviction", 0)), "reason": _text(t.get("reason"), 300)}
    if t["action"] == "NONE":
        return view
    side = 1 if t["action"] == "LONG" else -1
    close, atr_abs = fact["close"], fact.get("atr14")
    stop, target = _num(t.get("stop")), _num(t.get("target"))
    hold = _num(t.get("maxHoldHours"))
    view.update(stop=stop, target=target, maxHoldHours=int(min(168, max(4, hold if hold is not None else 72))))
    distance = side * (close - stop) if stop is not None else None
    if not atr_abs or distance is None or not MIN_STOP_ATR * atr_abs <= distance <= MAX_STOP_ATR * atr_abs:
        view.update(valid=False, status="invalid-stop")
    elif target is not None and side * (target - close) <= 0:
        view.update(valid=False, status="invalid-target")
    else:
        view["valid"] = True
    return view


def parse_view(text: str, facts: dict) -> dict:
    start, end = text.find("{"), text.rfind("}")
    if start < 0 or end <= start:
        raise AnalystError("no JSON object in the model answer")
    try:
        raw = json.loads(text[start:end + 1])
    except json.JSONDecodeError as exc:
        raise AnalystError(f"unparseable JSON: {exc.msg}") from None
    views = raw.get("assets") if isinstance(raw, dict) else None
    if not isinstance(views, dict):
        raise AnalystError("answer has no assets object")
    assets = {}
    for sym, fact in facts["assets"].items():
        v = views.get(sym)
        if not isinstance(v, dict) or v.get("direction24h") not in DIRECTIONS:
            continue
        try:
            entry = {"direction": v["direction24h"], "probUp": _prob(v.get("probUp24h")),
                     "reason": _text(v.get("reason"), 400), "risks": _text(v.get("risks"), 200),
                     "price0": fact["close"], "breakout": None, "trade": _trade_view(v.get("trade"), fact)}
            b = v.get("breakout")
            if "breakout" in fact and isinstance(b, dict) and b.get("decision") in DECISIONS:
                entry["breakout"] = {"side": fact["breakout"]["side"], "level": fact["breakout"]["brokenLevel"],
                                     "decision": b["decision"], "probTarget": _prob(b.get("probTarget")),
                                     "reason": _text(b.get("reason"), 300)}
        except ValueError:
            continue
        assets[sym] = entry
    if not assets:
        raise AnalystError("no valid asset view in the answer")
    proposal = ai_parameter_lab.parse_proposal(raw.get("strategyProposal"), facts.get("strategyBaseline"))
    return {"macro": _text(raw.get("macro"), 300), "strategyProposal": proposal, "assets": assets}


def _grounding(candidate: dict) -> tuple[list, list, dict]:
    meta = candidate.get("groundingMetadata") if isinstance(candidate.get("groundingMetadata"), dict) else {}
    queries = [_text(q, 200) for q in meta.get("webSearchQueries") or [] if isinstance(q, str)][:10]
    sources = []
    for chunk in meta.get("groundingChunks") or []:
        web = chunk.get("web") if isinstance(chunk, dict) else None
        uri = web.get("uri") if isinstance(web, dict) else None
        if isinstance(uri, str) and uri.startswith("https://") and len(uri) <= 1000:
            sources.append({"title": _text(web.get("title") or web.get("domain"), 120), "uri": uri})
    info = {"keys": sorted(k for k in meta if isinstance(k, str))[:10],
            "chunks": len(meta.get("groundingChunks") or []), "supports": len(meta.get("groundingSupports") or [])}
    return queries, sources[:12], info


def _post(url: str, token: str, body: dict, timeout: float) -> dict:
    request = urllib.request.Request(url, data=json.dumps(body).encode("utf-8"), method="POST", headers={
        "Authorization": f"Bearer {token}", "Content-Type": "application/json; charset=utf-8"})
    try:
        with urllib.request.build_opener(NoRedirects).open(request, timeout=timeout) as response:
            raw = response.read(MAX_RESPONSE_BYTES + 1)
    except urllib.error.HTTPError as exc:
        raise AnalystError(f"HTTP {exc.code}: {_text(exc.read(400).decode('utf-8', 'replace'), 200)}") from None
    except (urllib.error.URLError, TimeoutError, OSError) as exc:
        raise AnalystError(f"network error: {exc.__class__.__name__}") from None
    if len(raw) > MAX_RESPONSE_BYTES:
        raise AnalystError("response too large")
    try:
        return json.loads(raw)
    except (json.JSONDecodeError, UnicodeDecodeError):
        raise AnalystError("response is not JSON") from None


def analyse(p: dict, trend: dict, bar_close: int, now: int, project: str, token: str, post=None,
            portfolio: dict | None = None, parameter_portfolio: dict | None = None) -> dict:
    facts = build_facts(trend, bar_close, portfolio, parameter_portfolio)
    if not facts["assets"]:
        raise AnalystError("no market facts for this close")
    system = SYSTEM.format(now=_iso(now), bar=_iso(bar_close), min_atr=MIN_STOP_ATR, max_atr=MAX_STOP_ATR)
    user_text = "Faits du système (JSON) :\n" + json.dumps(facts, separators=(",", ":"), ensure_ascii=False)
    prompt_bytes = len((system + "\n" + user_text).encode("utf-8"))
    max_input_bytes = int(p.get("maxInputBytesPerCall", 18000))
    if prompt_bytes > max_input_bytes:
        raise AnalystError(f"prompt too large for budget guard: {prompt_bytes} bytes > {max_input_bytes}")
    body = {
        "systemInstruction": {"parts": [{"text": system}]},
        "contents": [{"role": "user", "parts": [{"text": user_text}]}],
        "generationConfig": {"maxOutputTokens": int(p["maxOutputTokens"])},
    }
    started = time.monotonic()
    response = (post or _post)(endpoint(project, p["location"], p["model"]), token, body, float(p["timeoutSeconds"]))
    received = now + int((time.monotonic() - started) * 1000)
    candidates = response.get("candidates") if isinstance(response, dict) else None
    candidate = candidates[0] if isinstance(candidates, list) and candidates and isinstance(candidates[0], dict) else None
    if candidate is None:
        raise AnalystError("empty model response")
    parts = (candidate.get("content") or {}).get("parts") or []
    text = "".join(x["text"] for x in parts if isinstance(x, dict) and isinstance(x.get("text"), str) and not x.get("thought"))
    view = parse_view(text, facts)
    queries, sources, grounding = _grounding(candidate)
    usage = response.get("usageMetadata") if isinstance(response.get("usageMetadata"), dict) else {}
    return {
        "barClose": bar_close, "requestedAt": now, "analyzedAt": received, "model": p["model"],
        "modelVersion": _text(response.get("modelVersion"), 80), "horizonHours": int(p["horizonHours"]),
        "macro": view["macro"], "strategyProposal": view["strategyProposal"], "assets": view["assets"],
        "queries": queries, "sources": sources, "grounding": grounding,
        "usage": {k: int(usage[k]) for k in ("promptTokenCount", "candidatesTokenCount", "totalTokenCount")
                  if isinstance(usage.get(k), int)},
    }


def score(ai: dict, trend: dict, now: int) -> None:
    """Attach outcomes once known: 24h direction vs the later close, breakout view vs its shadow trade."""
    candles = {s: {c[0]: c for c in w.get("candles") or []} for s, w in (trend.get("watch") or {}).items()}
    evaluations = {(e["symbol"], e["barClose"]): e for e in trend.get("evaluations") or [] if "close" in e}
    for a in ai["analyses"]:
        target = a["barClose"] + a["horizonHours"] * 3_600_000 - H4_MS
        for sym, v in a["assets"].items():
            if "outcome" not in v and target + H4_MS <= now:
                c = candles.get(sym, {}).get(target)
                if c and v.get("price0"):
                    ret = c[4] / v["price0"] - 1
                    v["outcome"] = {"retPct": round(100 * ret, 3),
                                    "hit": None if v["direction"] == "NEUTRAL" else (ret > 0) == (v["direction"] == "UP")}
            b = v.get("breakout")
            e = evaluations.get((sym, a["barClose"]))
            if b and e and "result" not in b:
                b["ours"] = "taken" if e.get("taken") else "rejected"
                shadow = e.get("shadow") or {}
                if shadow.get("status") == "closed":
                    b["result"] = {"rNet": shadow["rNet"], "exitReason": shadow.get("exitReason")}


def _portfolio(ai: dict, trend: dict) -> dict:
    if not isinstance(ai.get("portfolio"), dict):
        capital = float((trend.get("params") or {}).get("startCapital") or 500.0)
        ai["portfolio"] = {"startCapital": capital, "equity": capital, "positions": [], "trades": []}
    return ai["portfolio"]


def simulate(ai: dict, trend: dict, now: int) -> None:
    """The AI's own trades, paper only: same risk per trade and costs as the system, closed candles only."""
    params = trend.get("params") or {}
    pf = _portfolio(ai, trend)
    pf.setdefault("entryAfterAnalysisSince", now)  # trades entered before this used the analysed bar's open
    cost_pct = 2 * (float(params.get("takerFeePct", 0.05)) + float(params.get("slippagePct", 0.025))) / 100.0
    risk_pct = float(params.get("riskPct", 1.0))
    candles = {s: sorted(w.get("candles") or [], key=lambda c: c[0]) for s, w in (trend.get("watch") or {}).items()}
    for pos in list(pf["positions"]):
        side = 1 if pos["side"] == "LONG" else -1
        for c in candles.get(pos["symbol"], []):
            if c[0] <= pos["lastBar"] or c[0] + H4_MS > now:
                continue
            o, h, low, close = c[1:5]
            later = c[0] > pos["entryTime"]
            exit_price = reason = None
            if (low <= pos["stop"]) if side > 0 else (h >= pos["stop"]):
                gapped = (o <= pos["stop"]) if side > 0 else (o >= pos["stop"])
                exit_price, reason = (o if gapped and later else pos["stop"]), "STOP"
            elif pos.get("target") is not None and ((h >= pos["target"]) if side > 0 else (low <= pos["target"])):
                gapped = (o >= pos["target"]) if side > 0 else (o <= pos["target"])
                exit_price, reason = (o if gapped and later else pos["target"]), "TARGET"
            elif c[0] + H4_MS >= pos["exitBy"]:
                exit_price, reason = close, "TIME"
            pos["lastBar"] = c[0]
            if exit_price is None:
                continue
            r_net = side * (exit_price - pos["entryPrice"]) / pos["risk"] - cost_pct * pos["entryPrice"] / pos["risk"]
            pnl = pos["stake"] * r_net
            pf["equity"] = round(pf["equity"] + pnl, 6)
            pf["positions"].remove(pos)
            pf["trades"].append({k: pos[k] for k in ("id", "symbol", "side", "entryTime", "entryPrice", "stop",
                                                     "target", "stake", "conviction", "reason")}
                                | {"exitTime": c[0] + H4_MS, "exitPrice": exit_price, "exitReason": reason,
                                   "rNet": round(r_net, 4), "pnl": round(pnl, 6), "equityAfter": pf["equity"]})
            break
    for a in ai["analyses"]:
        for sym, v in a["assets"].items():
            t = v.get("trade")
            if not t or t["action"] == "NONE" or not t.get("valid") or t.get("status"):
                continue
            if any(x["symbol"] == sym for x in pf["positions"]):
                t["status"] = "skipped-open"
                continue
            entry_candle = next((c for c in candles.get(sym, []) if c[0] >= a.get("analyzedAt", a["barClose"])), None)
            if entry_candle is None:
                if now - a["barClose"] > ENTRY_EXPIRY_MS:
                    t["status"] = "expired"
                continue
            side = 1 if t["action"] == "LONG" else -1
            entry = entry_candle[1]
            risk = side * (entry - t["stop"])
            if risk <= 0 or (t["target"] is not None and side * (t["target"] - entry) <= 0):
                t["status"] = "cancelled-gap"
                continue
            pf["positions"].append({
                "id": f"{sym}-{a['barClose']}", "symbol": sym, "side": t["action"], "entryTime": entry_candle[0],
                "entryPrice": entry, "stop": t["stop"], "target": t["target"], "risk": risk,
                "stake": round(pf["equity"] * risk_pct / 100.0, 6), "conviction": t["conviction"],
                "reason": t["reason"], "exitBy": entry_candle[0] + t["maxHoldHours"] * 3_600_000,
                "lastBar": entry_candle[0] - 1, "markR": 0.0})
            t["status"] = "opened"
    for pos in pf["positions"]:
        last = candles.get(pos["symbol"], [])[-1:] or [None]
        if last[0] and last[0][0] >= pos["entryTime"]:
            side = 1 if pos["side"] == "LONG" else -1
            pos["markPrice"] = last[0][4]
            pos["markR"] = round(side * (last[0][4] - pos["entryPrice"]) / pos["risk"], 4)
    pf["trades"] = pf["trades"][-MAX_PORTFOLIO_TRADES:]


def _portfolio_stats(pf: dict) -> dict:
    r = [t["rNet"] for t in pf["trades"]]
    marked = pf["equity"] + sum(p["stake"] * p.get("markR", 0.0) for p in pf["positions"])
    return {"trades": len(r), "wins": sum(1 for x in r if x > 0),
            "winRate": round(sum(1 for x in r if x > 0) / len(r), 4) if r else None,
            "avgR": round(sum(r) / len(r), 4) if r else None, "totalR": round(sum(r), 4),
            "open": len(pf["positions"]), "equityMarked": round(marked, 6),
            "returnPct": round(100 * (marked / pf["startCapital"] - 1), 4)}


def _month_utc(now: int) -> str:
    return datetime.datetime.fromtimestamp(now / 1000, datetime.timezone.utc).strftime("%Y-%m")


def _monthly_budget(ai: dict, p: dict, now: int) -> dict:
    """Reset the portfolio's internal spend reservation at the start of each UTC month."""
    month = _month_utc(now)
    budget = ai.get("budget")
    if not isinstance(budget, dict) or budget.get("monthUtc") != month:
        budget = {"monthUtc": month, "calls": 0, "reservedUsd": 0.0, "estimatedUsd": 0.0}
    budget["maxCallsPerMonth"] = max(0, int(p.get("maxCallsPerMonth", 200)))
    budget["reservedCostPerCallUsd"] = max(0.0, float(p.get("reservedCostPerCallUsd", 0.02)))
    budget["limitUsd"] = max(0.0, float(p.get("budgetMonthlyUsd", 4.0)))
    budget["inputPricePerMillionUsd"] = max(0.0, float(p.get("inputPricePerMillionUsd", 0.54)))
    budget["outputPricePerMillionUsd"] = max(0.0, float(p.get("outputPricePerMillionUsd", 4.50)))
    budget["maxInputBytesPerCall"] = max(0, int(p.get("maxInputBytesPerCall", 18000)))
    budget["maxOutputTokens"] = max(0, int(p.get("maxOutputTokens", 2048)))
    budget["calls"] = max(0, int(budget.get("calls", 0)))
    budget["reservedUsd"] = max(0.0, float(budget.get("reservedUsd", 0.0)))
    budget["estimatedUsd"] = max(0.0, float(budget.get("estimatedUsd", 0.0)))
    ai["budget"] = budget
    return budget


def _worst_case_call_cost(budget: dict) -> float:
    # Conservative: each UTF-8 input byte is budgeted as one input token.
    input_cost = int(budget.get("maxInputBytesPerCall", 18000)) * float(budget.get("inputPricePerMillionUsd", 0.54))
    output_cost = int(budget.get("maxOutputTokens", 2048)) * float(budget.get("outputPricePerMillionUsd", 4.50))
    return (input_cost + output_cost) / 1_000_000


def _budget_available(budget: dict) -> bool:
    reserve = float(budget.get("reservedCostPerCallUsd", 0.02))
    limit = float(budget.get("limitUsd", 4.0))
    worst_case = _worst_case_call_cost(budget)
    return (
        int(budget.get("calls", 0)) < int(budget.get("maxCallsPerMonth", 200))
        and reserve + 1e-9 >= worst_case
        and float(budget.get("reservedUsd", 0.0)) + reserve <= limit + 1e-9
        and float(budget.get("estimatedUsd", 0.0)) + reserve <= limit + 1e-9
    )


def _estimated_call_cost(analysis: dict, budget: dict) -> float:
    usage = analysis.get("usage") if isinstance(analysis.get("usage"), dict) else {}
    prompt_tokens = max(0, int(usage.get("promptTokenCount", 0)))
    output_tokens = max(0, int(usage.get("candidatesTokenCount", 0)))
    return (
        prompt_tokens * float(budget.get("inputPricePerMillionUsd", 0.54))
        + output_tokens * float(budget.get("outputPricePerMillionUsd", 4.50))
    ) / 1_000_000


def _group(rows: list) -> dict:
    r = [b["result"]["rNet"] for b in rows if "result" in b]
    return {"count": len(rows), "closed": len(r), "wins": sum(1 for x in r if x > 0),
            "avgR": round(sum(r) / len(r), 4) if r else None, "totalR": round(sum(r), 4)}


def stats(ai: dict) -> dict:
    views = [v for a in ai["analyses"] for v in a["assets"].values()]
    scored = [v for v in views if "outcome" in v]
    hits = [v["outcome"]["hit"] for v in scored if v["outcome"]["hit"] is not None]
    brier = [(v["probUp"] / 100 - (1 if v["outcome"]["retPct"] > 0 else 0)) ** 2 for v in scored]
    breakouts = [v["breakout"] for v in views if v.get("breakout")]
    usage = [a.get("usage", {}).get("totalTokenCount", 0) for a in ai["analyses"]]
    return {
        "analyses": len(ai["analyses"]), "totalTokens": sum(usage),
        "direction": {"scored": len(scored), "called": len(hits), "neutral": len(scored) - len(hits),
                      "hits": sum(hits), "hitRate": round(sum(hits) / len(hits), 4) if hits else None,
                      "brier": round(sum(brier) / len(brier), 4) if brier else None, "brierRandom": 0.25},
        "breakouts": {f"{ours}_{dec}": _group([b for b in breakouts if b.get("ours") == ours and b["decision"] == dec])
                      for ours in ("taken", "rejected") for dec in ("GO", "NO_GO")},
        "byDecision": {dec: _group([b for b in breakouts if b["decision"] == dec]) for dec in ("GO", "NO_GO")},
        "portfolio": _portfolio_stats(ai["portfolio"]) if isinstance(ai.get("portfolio"), dict) else None,
        "parameterPortfolio": ai_parameter_lab._portfolio_stats(ai["parameterPortfolio"])
            if isinstance(ai.get("parameterPortfolio"), dict) else None,
    }


def _compact(ai: dict, now: int) -> None:
    """Older analyses keep only what scoring needs, so the dashboard file stays small."""
    for a in ai["analyses"]:
        if now - a["analyzedAt"] > COMPACT_AFTER_MS and not a.get("compact"):
            a.update(compact=True, macro="", queries=[], sources=[])
            for v in a["assets"].values():
                v["reason"] = v["risks"] = ""


def run(cfg: Config, now_ms: int | None = None, log=print, post=None, env=None) -> dict | None:
    p = cfg.get("aiAnalyst", {})
    if not p.get("enabled", False):
        log("ai: disabled")
        return None
    env = os.environ if env is None else env
    now = now_ms or int(time.time() * 1000)
    ai = persist.load_json(FILE, None)
    if not isinstance(ai, dict) or ai.get("version") != STATE_VERSION:
        # A schema/version change deliberately starts a clean €500 paper portfolio.
        # Old AI trades are not carried forward into this new experiment.
        ai = {"version": STATE_VERSION, "startedAt": now, "analyses": [], "attempts": {}}
    trend = persist.load_json(trend4h.FILE, None) or {}
    bar = max((w.get("barClose") or 0 for w in (trend.get("watch") or {}).values()), default=0)
    if isinstance(ai.get("parameterPortfolio"), dict):
        ai["parameterPortfolio"] = ai_parameter_lab.advance(
            ai["parameterPortfolio"], trend, ai.get("analyses") or [], now, bar
        )
    else:
        ai["parameterPortfolio"] = ai_parameter_lab.advance(None, trend, ai.get("analyses") or [], now, bar)
    project, token = env.get("GCP_PROJECT", "").strip(), env.get("GCP_ACCESS_TOKEN", "").strip()
    attempts = {k: v for k, v in (ai.get("attempts") or {}).items() if k.isdigit() and int(k) >= bar - H4_MS}
    budget = _monthly_budget(ai, p, now)
    simulate(ai, trend, now)
    status, error = "ok", None
    if not bar:
        status = "no-data"
    elif not project or not token:
        status = "not-configured"
    elif any(a["barClose"] == bar for a in ai["analyses"]):
        status = "up-to-date"
    elif now - bar > int(p.get("maxDelayMinutes", 90)) * 60_000:
        status = "skipped-late"  # Never backdate a decision on an old candle.
    elif attempts.get(str(bar), 0) >= int(p.get("maxAttemptsPerBar", 1)):
        status = "gave-up"
    elif not _budget_available(budget):
        status = "budget-exhausted"
    else:
        attempts[str(bar)] = attempts.get(str(bar), 0) + 1
        ai["attempts"] = attempts
        # Reserve budget durably BEFORE calling Vertex: a timeout cannot cause free retries.
        budget["calls"] = int(budget["calls"]) + 1
        budget["reservedUsd"] = round(float(budget["reservedUsd"]) + float(budget["reservedCostPerCallUsd"]), 6)
        ai.update(
            generatedAt=now, model=p.get("model", ""), horizonHours=int(p.get("horizonHours", 24)),
            budget=budget,
            lastRun={"at": now, "status": "request-reserved", "error": None, "barClose": bar},
        )
        persist.write_data_file(FILE, ai)
        try:
            analysis = analyse(p, trend, bar, now, project, token, post, ai["portfolio"], ai["parameterPortfolio"])
            estimate = _estimated_call_cost(analysis, budget)
            budget["estimatedUsd"] = round(float(budget["estimatedUsd"]) + estimate, 6)
            analysis["estimatedCostUsd"] = round(estimate, 6)
            if estimate > float(budget["reservedCostPerCallUsd"]) + 1e-9:
                status, error = "budget-overrun-guard", (
                    f"estimated call cost ${estimate:.4f} exceeded reservation "
                    f"${float(budget['reservedCostPerCallUsd']):.4f}; analysis discarded"
                )
            else:
                proposal = analysis.get("strategyProposal")
                if isinstance(proposal, dict):
                    proposal["effectiveForBarClose"] = bar + H4_MS
                ai["analyses"].append(analysis)
        except (AnalystError, KeyError, TypeError, ValueError) as exc:
            status, error = "error", _text(str(exc), 300)
    ai["attempts"] = attempts
    simulate(ai, trend, now)
    score(ai, trend, now)
    _compact(ai, now)
    ai["analyses"] = ai["analyses"][-MAX_ANALYSES:]
    ai.update(generatedAt=now, model=p.get("model", ""), horizonHours=int(p.get("horizonHours", 24)),
              budget=budget,
              lastRun={"at": now, "status": status, "error": error, "barClose": bar})
    persist.write_data_file(FILE, ai)
    log(f"ai: {status}" + (f" ({error})" if error else "")
        + f" | analyses {len(ai['analyses'])} | budget ${budget['reservedUsd']:.3f}/${budget['limitUsd']:.2f}")
    return ai


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description="Analyste IA (shadow) for Tendance 4H")
    parser.add_argument("--config", default=None, help="path to strategy.json")
    args = parser.parse_args(argv)
    cfg = Config.load(args.config)
    problems = cfg.validate()
    if problems:
        print("config invalid: " + "; ".join(problems), file=sys.stderr)
        return 1
    run(cfg)
    return 0


if __name__ == "__main__":
    sys.exit(main())
