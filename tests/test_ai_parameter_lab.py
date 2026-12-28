import pytest

from scanner import ai_parameter_lab as lab

H4 = lab.H4_MS
T0 = 1_700_000_000_000


def proposal(**overrides):
    params = {
        "channelBars": 20, "trailBars": 10, "stopAtr": 2.0, "trendEma": 200,
        "volumeLookback": 20, "volumeMultiple": 2.0, "maxFundingRate": 0.0003,
    }
    params.update(overrides)
    return {"regime": "trend", "confidence": 65, "reason": "Régime et volatilité cohérents.", "parameters": params}


@pytest.mark.parametrize("changes", [
    {"channelBars": 9}, {"channelBars": 41}, {"trailBars": 31}, {"trailBars": 25, "channelBars": 20},
    {"stopAtr": 0.9}, {"stopAtr": 3.1}, {"trendEma": 201}, {"volumeLookback": 21},
    {"volumeMultiple": 2.6}, {"maxFundingRate": 0.0007},
])
def test_proposal_rejects_out_of_bounds_parameters(changes):
    assert lab.parse_proposal(proposal(**changes)) is None


def test_proposal_accepts_broader_but_risk_locked_parameters():
    value = proposal(channelBars=36, trailBars=24, stopAtr=1.25, trendEma=175,
                     volumeLookback=30, volumeMultiple=1.1, maxFundingRate=0.0005)
    result = lab.parse_proposal(value)
    assert result is not None
    assert result["parameters"]["channelBars"] == 36
    assert result["parameters"]["trendEma"] == 175
    assert "riskPct" not in result["parameters"]


def candles(n=60, start=100.0, step=0.1):
    return [[T0 + i * H4, start + i * step, start + i * step + 1,
             start + i * step - 1, start + i * step] for i in range(n)]


def trend_state(bar_close, watch_candles):
    return {
        "params": {
            "symbols": ["AAAUSDT"], "trendSymbol": "AAAUSDT", "channelBars": 5, "trailBars": 3,
            "atrPeriod": 3, "stopAtr": 2.0, "trendEma": 200, "volumeLookback": 20,
            "volumeMultiple": 2.0, "maxFundingRate": 0.0003, "riskPct": 1.0, "maxPositions": 5,
            "maxLeverage": 5.0, "startCapital": 500.0, "takerFeePct": 0.05, "slippagePct": 0.025,
        },
        "watch": {"AAAUSDT": {
            "barClose": bar_close, "candles": watch_candles, "price": watch_candles[-1][4],
            "trendClose": 200.0, "trendEma": 190.0, "trendEmaCandidates": {"100": 190.0, "200": 190.0},
            "volumeLookbackCandidates": {"10": 3.0, "15": 3.0, "20": 3.0, "30": 3.0, "40": 3.0},
            "relVolume": 3.0, "fundingRate": 0.0001,
        }},
        "stats": {"trades": 0, "winRate": None, "avgR": None, "returnPct": 0.0, "maxDrawdownPct": 0.0, "equityMarked": 500.0},
        "equity": 500.0, "startCapital": 500.0,
    }


def test_new_parameter_portfolio_starts_fresh_without_backfill():
    trend = trend_state(T0 + 60 * H4, candles(60))
    pf = lab.advance(None, trend, [], T0 + 60 * H4, T0 + 60 * H4)
    assert pf["startCapital"] == 500.0
    assert pf["referencePortfolio"]["startCapital"] == 500.0
    assert pf["referencePortfolio"]["mode"] == "reference-parameters-paper"
    assert pf["lastProcessedBar"] == T0 + 60 * H4
    assert pf["trades"] == [] and pf["positions"] == []
    assert pf["referencePortfolio"]["trades"] == [] and pf["referencePortfolio"]["positions"] == []


def test_advance_is_idempotent_for_same_bar():
    bar_close = T0 + 60 * H4
    rows = candles(60)
    trend = trend_state(bar_close, rows)
    pf = lab.advance(None, trend, [], bar_close, bar_close)
    same = lab.advance(pf, trend, [], bar_close + 60_000, bar_close)
    assert same["lastProcessedBar"] == bar_close
    assert same["stats"]["trades"] == 0
    assert same["comparison"]["returnDeltaPct"] == 0.0
    assert same["comparison"]["adaptiveTrades"] == same["comparison"]["referenceTrades"] == 0


def test_experiment_context_reports_comparable_metrics_and_locks_risk():
    trend = trend_state(T0 + 60 * H4, candles(60))
    pf = lab.advance(None, trend, [], T0 + 60 * H4, T0 + 60 * H4)
    trend["params"]["riskPct"] = 3.0
    trend["params"]["channelBars"] = 25
    ctx = lab.experiment_context(pf, trend)
    assert ctx["riskAndExecutionLocked"]["riskPct"] == 1.0
    assert ctx["referenceParameters"]["channelBars"] == 5
    assert "adaptivePaperResults" in ctx



def test_ai_parameters_are_applied_only_to_the_next_bar_against_a_fixed_reference():
    old_bar = T0 + 59 * H4
    next_bar = T0 + 60 * H4
    history = candles(59, start=100.0, step=0.0)
    signal = [T0 + 59 * H4, 100.0, 111.0, 99.0, 110.0]
    prior_trend = trend_state(old_bar, history)
    pf = lab.advance(None, prior_trend, [], old_bar, old_bar)

    current_trend = trend_state(next_bar, history + [signal])
    # Even if the config changes after the experiment starts, its reference params/risk stay fixed.
    current_trend["params"]["channelBars"] = 25
    current_trend["params"]["riskPct"] = 3.0
    chosen = {
        "barClose": old_bar,
        "strategyProposal": {"regime": "trend", "confidence": 70, "reason": "Volatilité en expansion.",
                             "parameters": {
                                 "channelBars": 10, "trailBars": 5, "stopAtr": 1.5,
                                 "trendEma": 200, "volumeLookback": 20,
                                 "volumeMultiple": 1.0, "maxFundingRate": 0.0003,
                             }},
    }
    pf = lab.advance(pf, current_trend, [chosen], next_bar + 1, next_bar)
    assert pf["lastProcessedBar"] == next_bar
    assert pf["pending"] and pf["pending"][0]["entryTime"] == next_bar
    assert pf["pending"][0]["parameters"]["channelBars"] == 10
    assert pf["referencePortfolio"]["pending"]
    assert pf["referencePortfolio"]["pending"][0]["parameters"]["channelBars"] == 5
    assert pf["referencePortfolio"]["currentParams"]["channelBars"] == 5



def test_missed_pending_entry_is_expired_instead_of_backdated():
    pf = {
        "pending": [{
            "symbol": "AAAUSDT", "entryTime": T0, "side": "LONG", "id": "missed",
            "riskPerUnit": 2.0, "stake": 5.0, "parameters": {"trailBars": 5},
        }],
        "positions": [], "equity": 500.0, "skipped": 0,
    }
    lab._fill_pending(pf, "AAAUSDT", [T0, 100, 101, 99, 100], {"maxLeverage": 5.0},
                      allow_entry=False)
    assert pf["pending"] == []
    assert pf["positions"] == []
    assert pf["skipped"] == 1
