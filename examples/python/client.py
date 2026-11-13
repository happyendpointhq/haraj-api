"""Minimal client for the Haraj API on RapidAPI.

Set RAPIDAPI_KEY in your environment (or in a .env file at the repo root).
"""

import os
from datetime import datetime, timezone

import requests

HOST = "haraj2.p.rapidapi.com"


def _load_dotenv():
    """Read RAPIDAPI_KEY from a .env in the current folder or the repo root, if present."""
    root = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..")
    for path in (".env", os.path.join(root, ".env")):
        if os.path.exists(path):
            for line in open(path, encoding="utf-8"):
                key, sep, value = line.strip().partition("=")
                if sep and value and not key.startswith("#"):
                    os.environ.setdefault(key.strip(), value.strip())


_load_dotenv()


def get(path, **params):
    """GET an endpoint and return the `data` object of the response."""
    key = os.environ.get("RAPIDAPI_KEY")
    if not key:
        raise SystemExit("Set RAPIDAPI_KEY first (see .env.example).")
    response = requests.get(
        f"https://{HOST}{path}",
        params={k: v for k, v in params.items() if v is not None},
        headers={"x-rapidapi-host": HOST, "x-rapidapi-key": key},
        timeout=60,
    )
    response.raise_for_status()
    body = response.json()
    if not body.get("success", True):
        raise RuntimeError(f"{path} failed: {body}")
    return body["data"]


def price_sar(listing):
    """The asking price in SAR and what kind of number it is.

    Haraj prices are whatever the seller typed: often nothing, sometimes a short form
    ("35" for 35,000), sometimes a placeholder such as 1,111,111. Returns (value, kind)
    with kind one of "price", "none", "short" or "placeholder", so you can decide what to
    keep instead of averaging junk.
    """
    raw = ((listing.get("price") or {}).get("input_price") or "").strip()
    if not raw.isdigit() or int(raw) == 0:
        return None, "none"
    value = int(raw)
    if value < 1000:
        return value, "short"
    if len(raw) >= 5 and (len(set(raw)) == 1 or raw.strip("9") == ""):
        return value, "placeholder"
    return value, "price"


def posted(listing):
    """post_date is Unix seconds."""
    return datetime.fromtimestamp(listing["post_date"], tz=timezone.utc)


def median(values):
    values = sorted(values)
    if not values:
        return None
    mid = len(values) // 2
    return values[mid] if len(values) % 2 else (values[mid - 1] + values[mid]) / 2
