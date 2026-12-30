#!/usr/bin/env python3
"""Minimal zero-dependency Python quickstart for Finewisdom API (https://finewisdom.top)."""
import json
import os
import urllib.parse
import urllib.request

TOKEN = os.environ.get("FINEWISDOM_TOKEN", "")
if not TOKEN:
    raise SystemExit("Set FINEWISDOM_TOKEN=fw_xxx (get 20 free calls at https://finewisdom.top/console/)")


def call_finewisdom(method, **params):
    qs = {"token": TOKEN, "method": method}
    qs.update({k: v for k, v in params.items() if v is not None})
    url = "https://finewisdom.top/api?" + urllib.parse.urlencode(qs)
    with urllib.request.urlopen(url, timeout=60) as resp:
        return json.loads(resp.read().decode("utf-8"))


if __name__ == "__main__":
    result = call_finewisdom("weibo_hot_search")
    print("Status:", result.get("status"), "| Message:", result.get("message"))
    print(json.dumps(result.get("data"), ensure_ascii=False, indent=2)[:1200])
