"""Example workflow for Youdao Document Translation API.

The sample uses the published public endpoints and request fields. It has not
been live-tested with a real account. Confirm file formats and language pairs
for your service instance before use.
"""
from __future__ import annotations

import base64
import os
import time
import uuid
from pathlib import Path

import requests

from youdao_signing import make_sign

BASE_URL = "https://openapi.youdao.com/file_trans"


def common_auth(value: str) -> dict[str, str]:
    APP_KEY = os.environ["YOUDAO_APP_KEY"]
    APP_SECRET = os.environ["YOUDAO_APP_SECRET"]
    salt = str(uuid.uuid4())
    curtime = str(int(time.time()))
    return {
        "appKey": APP_KEY,
        "salt": salt,
        "curtime": curtime,
        "sign": make_sign(APP_KEY, value, salt, curtime, APP_SECRET),
        "docType": "json",
        "signType": "v3",
    }


def upload_document(path: str, source: str, target: str) -> str:
    file_path = Path(path)
    size = file_path.stat().st_size
    if not size or 4 * ((size + 2) // 3) > 40_000_000:
        raise ValueError("Empty file or Base64 exceeds conservative 40 MB threshold")
    q = base64.b64encode(file_path.read_bytes()).decode("ascii")
    data = {
        "q": q,
        "fileName": file_path.name,
        "fileType": file_path.suffix.lstrip(".").lower(),
        "langFrom": source,
        "langTo": target,
        **common_auth(q),
    }
    response = requests.post(f"{BASE_URL}/upload", data=data, timeout=120)
    response.raise_for_status()
    payload = response.json()
    if str(payload.get("errorCode")) != "0":
        raise RuntimeError(f"Upload failed: {payload}")
    return payload["flownumber"]


def query_status(flownumber: str) -> dict:
    data = {"flownumber": flownumber, **common_auth(flownumber)}
    response = requests.post(f"{BASE_URL}/query", data=data, timeout=30)
    response.raise_for_status()
    payload = response.json()
    if str(payload.get("errorCode")) != "0":
        raise RuntimeError(f"Query failed: {payload}")
    # Public docs describe status as text but show a numeric sample.
    payload["status"] = str(payload.get("status", ""))
    return payload


def download_document(flownumber: str, output_path: str, file_type: str = "word") -> None:
    data = {
        "flownumber": flownumber,
        "downloadFileType": file_type,
        **common_auth(flownumber),
    }
    response = requests.post(f"{BASE_URL}/download", data=data, timeout=120)
    response.raise_for_status()
    content_type = response.headers.get("Content-Type", "").lower()
    media = content_type.split(";", 1)[0].strip()
    if media == "application/json" or media.endswith("+json"):
        # The public page says JSON indicates failure, but its displayed failure
        # example uses errorCode "0". Inspect the payload; do not assume a code.
        raise RuntimeError(f"Provider returned JSON instead of a file stream: {response.json()}")
    if not media or media.startswith("text/") or not response.content:
        raise RuntimeError("Unexpected or empty file response")
    with Path(output_path).open("xb") as output:
        output.write(response.content)


def wait_until_complete(flownumber: str, timeout: float = 600, interval: float = 5) -> dict:
    """Bounded polling; interval and timeout are client policies, not provider SLA."""
    if timeout <= 0 or interval < 0:
        raise ValueError("Invalid polling configuration")
    deadline = time.monotonic() + timeout
    while time.monotonic() < deadline:
        result = query_status(flownumber)
        status = str(result.get("status", ""))
        if status == "4":
            return result
        if status not in {"1", "2", "3", "5"}:
            raise RuntimeError(f"Task failed or unknown status: {status}")
        time.sleep(min(interval, max(0, deadline - time.monotonic())))
    raise TimeoutError("Polling stopped; resume with saved flownumber")


if __name__ == "__main__":
    import argparse
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("input")
    parser.add_argument("output")
    parser.add_argument("--source", default="en")
    parser.add_argument("--target", default="zh-CHS")
    parser.add_argument("--format", choices=["word", "ppt", "xlsx", "pdf"], default="word")
    args = parser.parse_args()
    if Path(args.output).exists():
        parser.error("Output already exists")
    flownumber = upload_document(args.input, args.source, args.target)
    print("Save this task ID:", flownumber, flush=True)
    wait_until_complete(flownumber)
    download_document(flownumber, args.output, args.format)
    print("Saved:", args.output)
