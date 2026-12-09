"""Independent paper-only comparison of the optimised strategy with 1.5 ATR stops."""
from __future__ import annotations

import copy
import sys
import time

from .config import Config
from . import persist, trend_opti

FILE = "trend-opti-atr15-paper.json"


def run(cfg: Config, client=None, now_ms: int | None = None, log=print) -> dict | None:
    if not cfg.get("trendOptiAtr15.enabled", False):
        log("trend-opti-atr15: disabled")
        return None
    data = copy.deepcopy(cfg.raw)
    data["trend4h"]["stopAtr"] = 1.5
    data["trendOpti"]["h1StopAtr"] = 1.5
    data["trendOpti"]["enabled"] = True
    now = now_ms or int(time.time() * 1000)
    existing = persist.load_json(FILE, None)
    metadata = None
    if not existing or existing.get("version") == 0:
        reference = persist.load_json(trend_opti.FILE, None)
        stats = reference.get("stats", {}) if reference else {}
        baseline = stats.get("equityMarked")
        generated = reference.get("generatedAt", 0) if reference else 0
        if (reference is None or reference.get("lastRun", {}).get("status") != "ok"
                or not isinstance(baseline, (int, float)) or baseline <= 0
                or not isinstance(generated, (int, float)) or not 0 <= now - generated <= 300_000):
            raise ValueError("Comparaison impossible : portefeuille de référence absent ou non actualisé.")
        metadata = {"comparison": {"referenceStartEquity": baseline, "referenceStartAt": generated}}
    return trend_opti.run(Config(data), client, now, log, filename=FILE, fresh_after_start=True,
                          initial_metadata=metadata)


def main() -> int:
    cfg = Config.load()
    errors = cfg.validate()
    if errors:
        print("config invalid: " + "; ".join(errors), file=sys.stderr)
        return 1
    run(cfg)
    return 0


if __name__ == "__main__":
    sys.exit(main())
