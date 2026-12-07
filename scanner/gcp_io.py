"""Google Cloud plumbing for the Binance demo copy (standard library only).

GitHub (US runners, blocked by Binance) hands the simulation to a Cloud Run job in Paris and
collects the result:  GitHub -> bucket (trend-opti-paper.json) -> job run -> bucket
(execution-testnet.json) -> GitHub publishes. Every URL is checked by validate_gcp_url, which
pins project opti-trade-513710, bucket opti-trade-513710-tr-exec and job tr-binance-exec.
"""
from __future__ import annotations

import json
import time
import urllib.error
import urllib.parse
import urllib.request

from .network_security import (GCP_BUCKET, GCP_JOB, GCP_PROJECT, GCP_REGION, MAX_RESPONSE_BYTES,
                               METADATA_TOKEN_URL, NoRedirects, validate_gcp_url)


class GcpError(Exception):
    pass


def _open(opener, request, timeout=30) -> tuple[int, bytes]:
    validate_gcp_url(request.full_url)
    try:
        # URL validated just above.
        with opener.open(request, timeout=timeout) as resp:  # nosec B310
            raw = resp.read(MAX_RESPONSE_BYTES + 1)
            status = getattr(resp, "status", 200)
    except urllib.error.HTTPError as exc:
        return exc.code, exc.read(65536)
    except (urllib.error.URLError, TimeoutError, OSError) as exc:
        raise GcpError(f"network error {type(exc).__name__}") from None
    if len(raw) > MAX_RESPONSE_BYTES:
        raise GcpError("response too large")
    return status, raw


def metadata_token(opener=None) -> str:
    """Access token of the Cloud Run job's own service account."""
    opener = opener or urllib.request.build_opener(NoRedirects)
    req = urllib.request.Request(METADATA_TOKEN_URL, headers={"Metadata-Flavor": "Google"})
    status, raw = _open(opener, req, timeout=10)
    if status != 200:
        raise GcpError(f"metadata token: HTTP {status}")
    return json.loads(raw)["access_token"]


class Gcp:
    def __init__(self, token: str, opener=None, sleep=time.sleep, clock=time.time):
        if not token:
            raise GcpError("missing Google Cloud access token")
        self._token = token
        self._opener = opener or urllib.request.build_opener(NoRedirects)
        self.sleep, self.clock = sleep, clock

    def _call(self, method: str, url: str, body: bytes | None = None, ctype: str = "application/json"):
        headers = {"Authorization": f"Bearer {self._token}"}
        if body is not None:
            headers["Content-Type"] = ctype
        return _open(self._opener, urllib.request.Request(url, data=body, method=method, headers=headers))

    def download(self, name: str) -> bytes | None:
        status, raw = self._call("GET", f"https://storage.googleapis.com/storage/v1/b/{GCP_BUCKET}/o/{name}?alt=media")
        if status == 404:
            return None
        if status != 200:
            raise GcpError(f"download {name}: HTTP {status}")
        return raw

    def upload(self, name: str, data: bytes) -> None:
        q = urllib.parse.urlencode({"uploadType": "media", "name": name})
        status, _ = self._call("POST", f"https://storage.googleapis.com/upload/storage/v1/b/{GCP_BUCKET}/o?{q}", data)
        if status != 200:
            raise GcpError(f"upload {name}: HTTP {status}")

    def run_job(self, timeout_s: float = 170, poll_s: float = 5) -> dict:
        base = f"https://run.googleapis.com/v2/projects/{GCP_PROJECT}/locations/{GCP_REGION}"
        status, raw = self._call("POST", f"{base}/jobs/{GCP_JOB}:run", b"{}")
        if status != 200:
            raise GcpError(f"run job: HTTP {status} {raw[:300].decode('utf-8', 'replace')}")
        op = json.loads(raw)
        name = op.get("name", "")
        prefix = f"projects/{GCP_PROJECT}/locations/{GCP_REGION}/operations/"
        if not name.startswith(prefix):
            raise GcpError("unexpected operation name")
        deadline = self.clock() + timeout_s
        while not op.get("done"):
            if self.clock() > deadline:
                raise GcpError("job still running after the timeout")
            self.sleep(poll_s)
            status, raw = self._call("GET", f"https://run.googleapis.com/v2/{name}")
            if status != 200:
                raise GcpError(f"operation: HTTP {status}")
            op = json.loads(raw)
        if op.get("error"):
            raise GcpError(f"job failed: {op['error'].get('message', op['error'])}")
        return op
