"""Cloud Run job entry point (Paris): run the Binance demo copy where Binance accepts the connection.

    python -m scanner.binance_exec_job               # normal run, triggered by the GitHub scan
    python -m scanner.binance_exec_job --smoke-test  # one-off connection test on the demo account

Keys come from Secret Manager as environment variables (BINANCE_TESTNET_API_KEY / _SECRET).
The job downloads the simulation and its own state from the bucket, runs binance_exec, and
uploads the new state. It never touches GitHub: the next scan publishes the file.
"""
from __future__ import annotations

import argparse
import json
import sys

from . import binance_exec, persist
from .config import Config
from .gcp_io import Gcp, GcpError, metadata_token


def run_job(gcp: Gcp, cfg: Config, log=print, client=None, now_ms=None) -> int:
    paper = gcp.download(binance_exec.SOURCE)
    if paper is None:
        log("job: simulation absente du bucket, rien a faire")
        return 1
    persist.write_data_file(binance_exec.SOURCE, json.loads(paper))
    state = gcp.download(binance_exec.FILE)
    if state is not None:
        persist.write_data_file(binance_exec.FILE, json.loads(state))
    st = binance_exec.run(cfg, client, now_ms, log=log, force=True)
    if st is None:
        return 0
    gcp.upload(binance_exec.FILE, json.dumps(st, allow_nan=False).encode("utf-8"))
    log(f"job: etat envoye ({(st.get('lastRun') or {}).get('status')})")
    return 0


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--smoke-test", action="store_true")
    parser.add_argument("--flatten", action="store_true")
    args = parser.parse_args(argv)
    if args.smoke_test:
        return binance_exec.main(["--smoke-test", *(["--flatten"] if args.flatten else [])])
    cfg = Config.load()
    problems = cfg.validate()
    if problems:
        print("config invalid: " + "; ".join(problems), file=sys.stderr)
        return 1
    try:
        return run_job(Gcp(metadata_token()), cfg)
    except (GcpError, ValueError) as exc:
        print(f"job failed: {exc}", file=sys.stderr)
        return 1


if __name__ == "__main__":
    sys.exit(main())
