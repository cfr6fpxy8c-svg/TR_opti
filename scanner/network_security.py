"""Outbound market requests are limited to known public HTTPS API routes."""
from __future__ import annotations

import urllib.parse
import urllib.request

BASE_URLS = {
    "https://fapi.binance.com/fapi/v1",
    "https://www.binance.com/fapi/v1",
    "https://data-api.binance.vision/api/v3",
    "https://api.bybit.com",
}
_BINANCE_ROUTES = {"exchangeInfo", "ticker/24hr", "klines", "premiumIndex", "openInterest"}
_BYBIT_ROUTES = {"instruments-info", "tickers", "kline", "open-interest"}
MAX_RESPONSE_BYTES = 8 * 1024 * 1024


def validate_market_url(url: str) -> None:
    parsed = urllib.parse.urlsplit(url)
    if (parsed.scheme != "https" or parsed.username is not None
            or parsed.password is not None or parsed.fragment
            or parsed.port not in (None, 443)):
        raise ValueError("market API requires HTTPS without credentials or fragments")
    routes = set()
    for base in BASE_URLS:
        parts = urllib.parse.urlsplit(base)
        if parsed.hostname == parts.hostname:
            names = _BYBIT_ROUTES if parts.hostname == "api.bybit.com" else _BINANCE_ROUTES
            prefix = "/v5/market/" if parts.hostname == "api.bybit.com" else parts.path + "/"
            routes.update(prefix + name for name in names)
    if parsed.path not in routes:
        raise ValueError("market API host or route is not allowed")


# Signed trading requests may only reach the Binance futures DEMO environment (fictitious funds).
# The real-money host fapi.binance.com is deliberately absent and can never be used for orders.
TRADING_TESTNET_HOST = "demo-fapi.binance.com"
TRADING_TESTNET_BASE = f"https://{TRADING_TESTNET_HOST}"
_TRADING_ROUTES = {
    "/fapi/v1/time", "/fapi/v1/exchangeInfo", "/fapi/v1/ticker/price", "/fapi/v1/positionSide/dual", "/fapi/v1/leverage",
    "/fapi/v1/order", "/fapi/v1/algoOrder", "/fapi/v1/openAlgoOrders", "/fapi/v1/userTrades",
    "/fapi/v2/positionRisk", "/fapi/v3/positionRisk", "/fapi/v2/balance", "/fapi/v3/balance",
}


def validate_trading_url(url: str) -> None:
    parsed = urllib.parse.urlsplit(url)
    if (parsed.scheme != "https" or parsed.hostname != TRADING_TESTNET_HOST
            or parsed.username is not None or parsed.password is not None or parsed.fragment
            or parsed.port not in (None, 443) or parsed.path not in _TRADING_ROUTES):
        raise ValueError("trading requests are restricted to the Binance futures demo environment")


# Google Cloud calls of the Binance demo copy are pinned to ONE project, bucket and job.
GCP_PROJECT = "opti-trade-513710"
GCP_REGION = "europe-west9"
GCP_JOB = "tr-binance-exec"
GCP_BUCKET = "opti-trade-513710-tr-exec"
GCP_OBJECTS = ("trend-opti-paper.json", "execution-testnet.json")
# Public endpoint URL of the metadata server, not a credential.
METADATA_TOKEN_URL = "http://metadata.google.internal/computeMetadata/v1/instance/service-accounts/default/token"  # nosec B105
_RUN_PREFIX = f"/v2/projects/{GCP_PROJECT}/locations/{GCP_REGION}"


def validate_gcp_url(url: str) -> None:
    if url == METADATA_TOKEN_URL:  # link-local metadata server, plain HTTP by design
        return
    parsed = urllib.parse.urlsplit(url)
    ok = parsed.scheme == "https" and parsed.username is None and parsed.password is None \
        and not parsed.fragment and parsed.port in (None, 443)
    path = parsed.path
    if ok and parsed.hostname == "storage.googleapis.com":
        ok = path in {f"/storage/v1/b/{GCP_BUCKET}/o/{name}" for name in GCP_OBJECTS} \
            or path == f"/upload/storage/v1/b/{GCP_BUCKET}/o"
    elif ok and parsed.hostname == "run.googleapis.com":
        tail = path[len(_RUN_PREFIX):] if path.startswith(_RUN_PREFIX + "/") else ""
        ok = tail == f"/jobs/{GCP_JOB}:run" or (tail.startswith("/operations/") and "/" not in tail[12:] and len(tail) > 12)
    else:
        ok = False
    if not ok:
        raise ValueError(f"Google Cloud calls are restricted to project {GCP_PROJECT}, bucket {GCP_BUCKET} and job {GCP_JOB}")


class NoRedirects(urllib.request.HTTPRedirectHandler):
    def redirect_request(self, req, fp, code, msg, headers, newurl):
        # No request may escape the allowlist through an upstream redirect.
        return None
