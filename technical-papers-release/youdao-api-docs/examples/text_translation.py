"""Example: call Youdao Text Translation API from a trusted Python backend."""
from __future__ import annotations

import os
import time
import uuid

import requests

from youdao_signing import make_sign

URL = "https://openapi.youdao.com/api"


def translate(text: str, source: str = "auto", target: str = "en") -> list[str]:
    APP_KEY = os.environ["YOUDAO_APP_KEY"]
    APP_SECRET = os.environ["YOUDAO_APP_SECRET"]
    salt = str(uuid.uuid4())
    curtime = str(int(time.time()))
    params = {
        "q": text,
        "from": source,
        "to": target,
        "appKey": APP_KEY,
        "salt": salt,
        "curtime": curtime,
        "signType": "v3",
        "sign": make_sign(APP_KEY, text, salt, curtime, APP_SECRET),
    }
    response = requests.post(URL, data=params, timeout=30)
    response.raise_for_status()
    payload = response.json()
    if str(payload.get("errorCode")) != "0":
        raise RuntimeError(f"Youdao API error: {payload.get('errorCode')}")
    return payload.get("translation", [])


if __name__ == "__main__":
    print(translate("Documentation should help developers complete a task.", "en", "zh-CHS"))
