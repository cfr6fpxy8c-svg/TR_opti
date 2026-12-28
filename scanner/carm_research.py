"""Budgeted, explicit LLM factor hypothesis search for CARM.

Only a manual workflow dispatch should call this module. The standard scan never
uses a model. No Google Search grounding is configured.
"""
from __future__ import annotations

import base64
import json
import math
import os
import re
import shutil
import subprocess  # nosec B404 -- git is invoked with fixed argument arrays, never through a shell
import time
import urllib.error
import urllib.request

from . import carm, persist

MODEL = "gemini-3.5-flash"
INPUT_RATE = 1.50
OUTPUT_RATE = 9.00
MAX_OUTPUT_TOKENS = 512
MAX_PROMPT_CHARS = 12000
RESERVE_PER_CALL = 0.04
RESERVE_LIMIT = 4.00
MAX_MONTHLY_CALLS = 100
MAX_SAVED_RUNS = 36

RANGES = {
    "score": (0.0, 100.0), "riskReward": (0.0, 5.0),
    "atrPercent": (0.0, 5.0), "relativeVolume": (0.0, 10.0),
    "rsi": (0.0, 100.0), "adx": (0.0, 100.0),
    "fundingRatePct": (-0.1, 0.1), "fundingExtreme": (0.0, 1.0),
    "displacement": (0.0, 1.0), "fvgFresh": (0.0, 1.0),
    "orderBlockFresh": (0.0, 1.0),
    "htfAlignment": (0.0, 20.0), "marketStructure": (0.0, 20.0),
    "liquiditySmc": (0.0, 20.0), "momentum": (0.0, 15.0),
    "volumeComponent": (0.0, 10.0), "volatility": (0.0, 5.0),
    "riskRewardComponent": (0.0, 10.0), "contextComponent": (0.0, 10.0),
}


def _num(value):
    if isinstance(value, bool) or not isinstance(value, (int, float)):
        return None
    x = float(value)
    return x if math.isfinite(x) else None


def _time(row, key):
    value = row.get(key)
    return int(value) if isinstance(value, (int, float)) and not isinstance(value, bool) and value > 0 else None


def _label(row):
    if row.get("status") not in ("WIN", "LOSS"):
        return None
    return _num(row.get("rMultipleNet"))


def _feature(row, name):
    if name in ("displacement", "fundingExtreme"):
        return 1.0 if row.get(name) is True else 0.0
    if name in ("fvgFresh", "orderBlockFresh"):
        key = "fvg" if name == "fvgFresh" else "orderBlock"
        obj = row.get(key)
        return 1.0 if isinstance(obj, dict) and obj.get("fresh") is True else 0.0
    component_map = {"htfAlignment": "htfAlignment", "marketStructure": "marketStructure",
                     "liquiditySmc": "liquiditySmc", "momentum": "momentum",
                     "volumeComponent": "volume", "volatility": "volatility",
                     "riskRewardComponent": "riskReward", "contextComponent": "context"}
    if name in component_map:
        obj = row.get("components") if isinstance(row.get("components"), dict) else {}
        return _num(obj.get(component_map[name]))
    return _num(row.get(name))


def _resolved(rows):
    return [r for r in rows if isinstance(r, dict) and _label(r) is not None
            and _time(r, "generatedAt") is not None and _time(r, "closedAt") is not None]


def _aggregate(rows, cutoff):
    train = [r for r in _resolved(rows)
             if (_time(r, "generatedAt") or 0) < cutoff and (_time(r, "closedAt") or 0) < cutoff]
    result = {"resolvedTrainingRows": len(train), "features": {}}
    for name in RANGES:
        vals = [(_feature(r, name), _label(r)) for r in train]
        vals = [(x, y) for x, y in vals if x is not None and y is not None]
        if len(vals) < 10:
            continue
        xs = sorted(x for x, _ in vals)
        median = xs[len(xs) // 2]
        low = [y for x, y in vals if x <= median]
        high = [y for x, y in vals if x > median]
        result["features"][name] = {
            "n": len(vals), "median": round(median, 5),
            "belowMedian": {"n": len(low), "meanNetR": round(sum(low) / len(low), 4) if low else None},
            "aboveMedian": {"n": len(high), "meanNetR": round(sum(high) / len(high), 4) if high else None},
        }
    return result


def _validate(raw, previous):
    rows = raw.get("hypotheses")
    if not isinstance(rows, list):
        return []
    valid = []
    for row in rows[:3]:
        if not isinstance(row, dict):
            continue
        feature, op, threshold = row.get("feature"), row.get("op"), _num(row.get("threshold"))
        if feature not in RANGES or op not in ("gte", "lte") or threshold is None:
            continue
        lo, hi = RANGES[feature]
        if not lo <= threshold <= hi:
            continue
        key = "{}:{}:{:g}".format(feature, op, threshold)
        if key in previous or any(x["key"] == key for x in valid):
            continue
        valid.append({"key": key, "feature": feature, "op": op, "threshold": threshold,
                      "reason": re.sub(r"\s+", " ", str(row.get("reason") or "")).strip()[:240]})
    return valid


def _matches(row, hypothesis):
    value = _feature(row, hypothesis["feature"])
    if value is None:
        return False
    return value >= hypothesis["threshold"] if hypothesis["op"] == "gte" else value <= hypothesis["threshold"]


def _metrics(rows, hypothesis):
    eligible = [r for r in rows if _label(r) is not None]
    selected = [r for r in eligible if _matches(r, hypothesis)]
    values = [_label(r) for r in selected]
    values = [x for x in values if x is not None]
    gains = sum(x for x in values if x > 0)
    losses = -sum(x for x in values if x < 0)
    return {
        "trades": len(values),
        "coverage": round(len(values) / len(eligible), 4) if eligible else None,
        "winRate": round(sum(x > 0 for x in values) / len(values), 4) if values else None,
        "expectancyNetR": round(sum(values) / len(values), 4) if values else None,
        "profitFactorNet": round(gains / losses, 4) if losses else (None if not gains else "inf"),
    }


def _reserve(state, now):
    current = carm._budget_state(state, now)
    raw_calls = current.get("requests", 0)
    raw_reserved = current.get("reservedUsd", 0.0)
    raw_estimated = current.get("estimatedUsd", 0.0)
    # A malformed or non-finite ledger must fail closed; never coerce booleans/strings to a valid budget.
    if (isinstance(raw_calls, bool) or not isinstance(raw_calls, int)
            or raw_calls < 0 or raw_calls > MAX_MONTHLY_CALLS):
        return False, "invalid-budget-ledger-calls", current
    if (isinstance(raw_reserved, bool) or not isinstance(raw_reserved, (int, float))
            or not math.isfinite(float(raw_reserved)) or raw_reserved < 0
            or raw_reserved > RESERVE_LIMIT):
        return False, "invalid-budget-ledger-reservation", current
    if (isinstance(raw_estimated, bool) or not isinstance(raw_estimated, (int, float))
            or not math.isfinite(float(raw_estimated)) or raw_estimated < 0
            or raw_estimated >= 5.0):
        return False, "invalid-budget-ledger-estimate", current
    calls, reserved, estimated = raw_calls, float(raw_reserved), float(raw_estimated)
    if calls >= MAX_MONTHLY_CALLS:
        return False, "monthly-call-cap", current
    if reserved + RESERVE_PER_CALL > RESERVE_LIMIT + 1e-9:
        return False, "monthly-reserve-cap", current
    if estimated + RESERVE_PER_CALL > RESERVE_LIMIT + 1e-9:
        return False, "monthly-estimated-cost-cap", current
    current["requests"] = calls + 1
    current["reservedUsd"] = round(reserved + RESERVE_PER_CALL, 4)
    current["lastRequestAt"] = now
    return True, "reserved", current


def _post(project, token, prompt, timeout=35.0):
    if not re.fullmatch(r"[a-z][a-z0-9-]{4,28}[a-z0-9]", project or ""):
        raise ValueError("invalid GCP project identifier")
    if len(prompt) > MAX_PROMPT_CHARS:
        raise ValueError("prompt exceeds character guard")
    url = ("https://aiplatform.googleapis.com/v1/projects/{}/locations/global/"
           "publishers/google/models/{}:generateContent").format(project, MODEL)
    body = {
        "contents": [{"role": "user", "parts": [{"text": prompt}]}],
        "generationConfig": {
            "maxOutputTokens": MAX_OUTPUT_TOKENS,
            "responseMimeType": "application/json",
            "thinkingConfig": {"thinkingLevel": "MINIMAL"},
        },
    }
    req = urllib.request.Request(url, data=json.dumps(body).encode("utf-8"), method="POST",
        headers={"Authorization": "Bearer " + token, "Content-Type": "application/json; charset=utf-8"})
    from .network_security import NoRedirects
    try:
        with urllib.request.build_opener(NoRedirects).open(req, timeout=timeout) as response:
            raw = response.read(1000001)
    except urllib.error.HTTPError as exc:
        raise ValueError("Vertex HTTP {}".format(exc.code)) from None
    except (urllib.error.URLError, TimeoutError, OSError) as exc:
        raise ValueError("Vertex network error: {}".format(exc.__class__.__name__)) from None
    if len(raw) > 1000000:
        raise ValueError("Vertex response too large")
    data = json.loads(raw.decode("utf-8"))
    candidates = data.get("candidates")
    if not isinstance(candidates, list) or not candidates:
        raise ValueError("Vertex returned no candidate")
    parts = (candidates[0].get("content") or {}).get("parts") or []
    answer = "".join(p.get("text", "") for p in parts if isinstance(p, dict) and isinstance(p.get("text"), str))
    result = json.loads(answer.strip())
    if not isinstance(result, dict):
        raise ValueError("model answer must be a JSON object")
    usage = data.get("usageMetadata")
    return {"result": result, "usage": usage if isinstance(usage, dict) else {},
            "modelVersion": str(data.get("modelVersion") or "")[:80]}


def _cost(usage, chars):
    incoming = usage.get("promptTokenCount")
    total = usage.get("totalTokenCount")
    if not isinstance(incoming, int) or incoming < 0:
        incoming = math.ceil(chars / 3)
    if not isinstance(total, int) or total < incoming:
        total = incoming + MAX_OUTPUT_TOKENS
    return round(incoming * INPUT_RATE / 1000000 + (total - incoming) * OUTPUT_RATE / 1000000, 6)


def _commit_reservation(env, now):
    """Durably publish the reservation before any paid request; fail closed if this is impossible."""
    token = (env.get("GH_TOKEN") or "").strip()
    branch = (env.get("DEFAULT_BRANCH") or "").strip()
    current_ref = (env.get("GITHUB_REF") or "").strip()
    if not token or not branch or current_ref != "refs/heads/" + branch:
        raise ValueError("budget reservation requires write token on the default branch")
    if not re.fullmatch(r"[A-Za-z0-9_.-]+", branch) or branch.startswith("-"):
        raise ValueError("invalid default branch for budget reservation")
    executable = shutil.which("git")
    if executable is None:
        raise ValueError("git is not available for durable budget reservation")

    def git(*args, env_override=None, check=True):
        proc = subprocess.run(
            [executable, *args], cwd=persist.repo_root(), capture_output=True, text=True,
            env=env_override, timeout=60,
        )  # nosec B603 -- fixed git executable, fixed argument array, no shell
        if check and proc.returncode != 0:
            raise ValueError("git reservation operation failed (exit {})".format(proc.returncode))
        return proc

    git("add", "--", "data/carm.json", "frontend/data/carm.json")
    if git("diff", "--cached", "--quiet", check=False).returncode == 0:
        raise ValueError("budget reservation produced no durable change")
    month = carm._month(now)
    git("-c", "user.name=github-actions[bot]", "-c",
        "user.email=41898282+github-actions[bot]@users.noreply.github.com",
        "commit", "-m", "chore(ai): reserve CARM Vertex budget " + month)

    auth = base64.b64encode(("x-access-token:" + token).encode()).decode()
    auth_env = dict(os.environ, GIT_CONFIG_COUNT="1",
                    GIT_CONFIG_KEY_0="http.https://github.com/.extraheader",
                    GIT_CONFIG_VALUE_0="AUTHORIZATION: basic " + auth,
                    GIT_TERMINAL_PROMPT="0")
    for attempt in range(3):
        git("pull", "--rebase", "origin", branch, env_override=auth_env)
        result = git("push", "origin", "HEAD:refs/heads/" + branch,
                     env_override=auth_env, check=False)
        if result.returncode == 0:
            return
        time.sleep(attempt + 1)
    raise ValueError("budget reservation push failed after three attempts")


def run(state, signals, env=None, now_ms=None, post=None):
    """Run one explicitly requested research call, or refuse before billing if gated."""
    env = os.environ if env is None else env
    now = now_ms or int(time.time() * 1000)
    result = {"at": now, "status": None, "model": MODEL, "hypotheses": [], "evaluation": []}
    project = (env.get("GCP_PROJECT") or "").strip()
    token = (env.get("GCP_ACCESS_TOKEN") or "").strip()
    if not project or not token:
        result.update(status="not-configured", detail="GCP project/access token missing")
        return result

    ordered = sorted((s for s in signals if isinstance(s, dict) and _time(s, "generatedAt") is not None),
                     key=lambda s: _time(s, "generatedAt") or 0)
    if len(ordered) < 80:
        result.update(status="insufficient-data", detail="fewer than 80 historical signals")
        return result
    cutoff = _time(ordered[int(len(ordered) * 0.70)], "generatedAt") or now
    train = [s for s in ordered if (_time(s, "generatedAt") or 0) < cutoff]
    holdout = [s for s in ordered if (_time(s, "generatedAt") or 0) >= cutoff]
    training_labels = [s for s in _resolved(train) if (_time(s, "closedAt") or 0) < cutoff]
    holdout_labels = [s for s in _resolved(holdout) if (_time(s, "closedAt") or 0) >= cutoff]
    if len(training_labels) < carm.MIN_TRAIN_SAMPLES or len(holdout_labels) < 15:
        result.update(status="insufficient-chronological-labels",
                      detail="training={}, holdout={}".format(len(training_labels), len(holdout_labels)))
        return result

    aggregate = _aggregate(train, cutoff)
    previous = set()
    for old in state.get("research", []) if isinstance(state.get("research"), list) else []:
        for h in old.get("hypotheses", []) if isinstance(old, dict) else []:
            if isinstance(h, dict) and isinstance(h.get("key"), str):
                previous.add(h["key"])
    payload = {
        "task": "Propose at most three single-factor research hypotheses. Return JSON only with hypotheses array, each item feature/op/threshold/reason. Never recommend trades.",
        "allowed_features_and_ranges": RANGES, "operators": ["gte", "lte"],
        "aggregate_training_window_only": aggregate,
        "previously_proposed_keys": sorted(previous)[-100:],
        "constraints": ["No code or factor combinations.", "No raw prices or trade identifiers.",
                        "No holdout inputs or results.", "Research candidates only; not approved strategy rules."]
    }
    prompt = json.dumps(payload, ensure_ascii=False, separators=(",", ":"))
    if len(prompt) > MAX_PROMPT_CHARS:
        result.update(status="prompt-too-large")
        return result
    ok, reason, budget = _reserve(state, now)
    if not ok:
        result.update(status="budget-blocked", detail=reason, budget=dict(budget))
        return result
    # Persist the reservation locally and remotely before any paid network access.
    # This prevents a cancelled runner from forgetting a request that may already have been billed.
    state["budget"] = carm._budget_state(state, now)
    persist.write_data_file(carm.FILE, state)
    try:
        _commit_reservation(env, now)
    except (ValueError, OSError, subprocess.SubprocessError) as exc:
        result.update(status="reservation-not-persisted", detail=str(exc)[:240])
        state.setdefault("research", []).append(result)
        state["research"] = state["research"][-MAX_SAVED_RUNS:]
        state["generatedAt"] = now
        persist.write_data_file(carm.FILE, state)
        return result
    try:
        response = (post or _post)(project, token, prompt)
        hypotheses = _validate(response["result"], previous)
        usage = response.get("usage") if isinstance(response.get("usage"), dict) else {}
        cost = _cost(usage, len(prompt))
        budget["estimatedUsd"] = round(float(budget.get("estimatedUsd", 0.0)) + cost, 6)
        result.update(status="ok" if hypotheses else "no-valid-hypotheses",
                      modelVersion=response.get("modelVersion"), usage=usage, estimatedUsd=cost)
    except (ValueError, KeyError, TypeError, json.JSONDecodeError) as exc:
        hypotheses = []
        result.update(status="error", detail=str(exc)[:240])
    result["hypotheses"] = hypotheses
    result["training"] = {"cutoff": cutoff, "signals": len(train), "resolvedLabels": len(training_labels)}
    result["holdout"] = {"signals": len(holdout), "resolvedLabels": len(holdout_labels)}
    for h in hypotheses:
        result["evaluation"].append({
            "key": h["key"], "feature": h["feature"], "op": h["op"], "threshold": h["threshold"],
            "reason": h["reason"], "train": _metrics(training_labels, h),
            "holdout": _metrics(holdout_labels, h),
            "warning": "Exploratory one-split result; not evidence to activate a strategy."
        })
    state.setdefault("research", []).append(result)
    state["research"] = state["research"][-MAX_SAVED_RUNS:]
    state["generatedAt"] = now
    state["budget"] = carm._budget_state(state, now)
    persist.write_data_file(carm.FILE, state)
    return result


if __name__ == "__main__":
    now = int(time.time() * 1000)
    state = persist.load_json(carm.FILE, None)
    if not isinstance(state, dict) or state.get("version") != carm.VERSION:
        state = {"version": carm.VERSION, "startedAt": now, "budgetLedger": {}, "research": []}
    payload = persist.load_json("signals.json", {})
    signals = payload.get("signals") if isinstance(payload, dict) else []
    output = run(state, signals if isinstance(signals, list) else [])
    print("CARM factor research:", output.get("status"), output.get("detail", ""))
