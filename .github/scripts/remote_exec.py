"""GitHub side of the Binance demo copy: hand the simulation to the Cloud Run job in Paris, run it,
collect its state. GitHub runners are refused by Binance (HTTP 451), the job is not.

Needs GCP_ACCESS_TOKEN (keyless Workload Identity Federation). Only project opti-trade-513710,
bucket opti-trade-513710-tr-exec and job tr-binance-exec are reachable (validate_gcp_url).
"""
from __future__ import annotations

import json
import os
from pathlib import Path
import sys

sys.path.insert(0, str(Path(__file__).resolve().parents[2]))
from scanner import binance_exec, persist  # noqa: E402
from scanner.config import Config  # noqa: E402
from scanner.gcp_io import Gcp, GcpError  # noqa: E402


def remote_run(gcp: Gcp, cfg: Config, log=print) -> int:
    if not cfg.get("executionTestnet.enabled", False):
        log("execution-testnet: disabled")
        return 0
    paper = persist.load_json(binance_exec.SOURCE, None)
    if not paper:
        log("execution-testnet: no simulation to copy")
        return 1
    gcp.upload(binance_exec.SOURCE, json.dumps(paper, allow_nan=False).encode("utf-8"))
    gcp.run_job()
    state = gcp.download(binance_exec.FILE)
    if state is None:
        log("execution-testnet: the job wrote no state")
        return 1
    st = json.loads(state)
    persist.write_data_file(binance_exec.FILE, st)
    s, run = st.get("stats") or {}, st.get("lastRun") or {}
    log(f"execution-testnet (Paris): {run.get('status')} | open {s.get('open')} | closed {s.get('closed')}"
        + (f" | errors: {'; '.join(run.get('errors') or [])}" if run.get("errors") else ""))
    return 0


def main() -> int:
    try:
        return remote_run(Gcp(os.environ.get("GCP_ACCESS_TOKEN", "")), Config.load())
    except (GcpError, ValueError) as exc:
        print(f"::error::Binance demo copy: {exc}")
        return 1


if __name__ == "__main__":
    sys.exit(main())
