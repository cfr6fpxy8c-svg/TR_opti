"""Cloud Run hand-off of the Binance demo copy: GitHub -> bucket -> job (Paris) -> bucket -> GitHub."""
import importlib.util
import io
import json
from pathlib import Path
import urllib.error

import pytest

from scanner import binance_exec as bx
from scanner import binance_exec_job, persist
from scanner.gcp_io import Gcp, GcpError
from scanner.network_security import validate_gcp_url
from test_binance_exec import FakeBinance, T0, H, cfg, paper, pos

spec = importlib.util.spec_from_file_location("remote_exec", Path(__file__).resolve().parents[1] / ".github/scripts/remote_exec.py")
remote_exec = importlib.util.module_from_spec(spec)
spec.loader.exec_module(remote_exec)

RUN = "https://run.googleapis.com/v2/projects/opti-trade-513710/locations/europe-west9"


def test_only_the_project_bucket_and_job_are_reachable():
    for url in (f"https://storage.googleapis.com/storage/v1/b/opti-trade-513710-tr-exec/o/execution-testnet.json",
                "https://storage.googleapis.com/upload/storage/v1/b/opti-trade-513710-tr-exec/o",
                f"{RUN}/jobs/tr-binance-exec:run", f"{RUN}/operations/abc-123"):
        validate_gcp_url(url)
    for url in ("https://storage.googleapis.com/storage/v1/b/other-bucket/o/execution-testnet.json",
                "https://storage.googleapis.com/storage/v1/b/opti-trade-513710-tr-exec/o/secrets.json",
                "https://run.googleapis.com/v2/projects/other-project/locations/europe-west9/jobs/tr-binance-exec:run",
                f"{RUN}/jobs/other-job:run", f"{RUN}/operations/a/b", "http://storage.googleapis.com/x"):
        with pytest.raises(ValueError):
            validate_gcp_url(url)


class Opener:
    """Fake Google APIs: an in-memory bucket and a job that runs `on_run` synchronously."""

    def __init__(self, on_run=None, polls=1):
        self.bucket, self.on_run, self.polls, self.urls = {}, on_run, polls, []

    def open(self, req, timeout):
        url = req.full_url
        self.urls.append(url)
        if "/upload/" in url:
            self.bucket[url.split("name=")[1]] = req.data
            return io.BytesIO(b"{}")
        if "storage/v1" in url:
            name = url.split("/o/")[1].split("?")[0]
            if name not in self.bucket:
                raise urllib.error.HTTPError(url, 404, "nf", {}, io.BytesIO(b"{}"))
            return io.BytesIO(self.bucket[name])
        if url.endswith(":run"):
            self.on_run and self.on_run(self)
            return io.BytesIO(json.dumps({"name": "projects/opti-trade-513710/locations/europe-west9/operations/op1",
                                          "done": self.polls == 0}).encode())
        self.polls -= 1
        return io.BytesIO(json.dumps({"name": "x", "done": self.polls <= 0}).encode())


@pytest.fixture()
def store(tmp_path, monkeypatch):
    monkeypatch.setattr(persist, "data_dir", lambda: tmp_path / "data")
    monkeypatch.setattr(persist, "frontend_data_dir", lambda: tmp_path / "front")


def test_job_reads_the_bucket_runs_the_copy_and_writes_its_state_back(store):
    op, ex = Opener(), FakeBinance()
    gcp = Gcp("tok", op, sleep=lambda s: None)
    op.bucket[bx.SOURCE] = json.dumps(paper()).encode()
    # The image's own `enabled` flag is ignored: GitHub is the only switch.
    assert binance_exec_job.run_job(gcp, cfg(enabled=False), log=lambda *_: None, client=ex, now_ms=T0) == 0
    op.bucket[bx.SOURCE] = json.dumps(paper([pos()])).encode()
    binance_exec_job.run_job(gcp, cfg(), log=lambda *_: None, client=ex, now_ms=T0 + H)
    st = json.loads(op.bucket[bx.FILE])
    assert st["startedAt"] == T0 and len(st["legs"]) == 1 and ex.pos["BTCUSDT"] == 5.0


def test_github_side_hands_off_runs_the_job_and_publishes_its_state(store):
    def job(op):
        op.bucket[bx.FILE] = json.dumps({"version": 1, "legs": [], "closed": [], "events": [],
                                         "stats": {"open": 0}, "lastRun": {"status": "ok"},
                                         "seen": json.loads(op.bucket[bx.SOURCE])["version"]}).encode()
    op = Opener(job, polls=2)
    persist.write_data_file(bx.SOURCE, paper())
    assert remote_exec.remote_run(Gcp("tok", op, sleep=lambda s: None), cfg(), log=lambda *_: None) == 0
    assert persist.load_json(bx.FILE, None)["seen"] == 1
    assert sum("/operations/" in u for u in op.urls) == 2


def test_github_side_does_nothing_when_disabled(store):
    op = Opener()
    assert remote_exec.remote_run(Gcp("tok", op), cfg(enabled=False), log=lambda *_: None) == 0 and not op.urls


def test_failed_job_is_reported():
    class Failing(Opener):
        def open(self, req, timeout):
            if req.full_url.endswith(":run"):
                return io.BytesIO(json.dumps({"name": "projects/opti-trade-513710/locations/europe-west9/operations/o",
                                              "done": True, "error": {"message": "boom"}}).encode())
            return super().open(req, timeout)
    with pytest.raises(GcpError, match="boom"):
        Gcp("tok", Failing()).run_job()
