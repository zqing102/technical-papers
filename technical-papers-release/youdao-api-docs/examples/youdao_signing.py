"""Minimal Youdao v3 signing helper for the independent documentation examples."""
from __future__ import annotations

import hashlib


def truncate(value: str) -> str:
    """Apply the input truncation rule described in Youdao's public docs."""
    length = len(value)
    if length <= 20:
        return value
    return f"{value[:10]}{length}{value[-10:]}"


def make_sign(
    app_key: str,
    value: str,
    salt: str,
    curtime: str,
    app_secret: str,
) -> str:
    """Return the lowercase SHA-256 hex digest for a v3 request."""
    raw = f"{app_key}{truncate(value)}{salt}{curtime}{app_secret}"
    return hashlib.sha256(raw.encode("utf-8")).hexdigest()
