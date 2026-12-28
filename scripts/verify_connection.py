#!/usr/bin/env python3
"""Verify a ProRouter connection for OpenCode (stdlib only).

Checks, in order:
  1. PROROUTER_API_KEY is set.
  2. GET  {base}/models      responds and lists models.
  3. POST {base}/chat/completions works (with --chat).

Exit codes: 0 ok, 1 config/network problem, 2 auth rejected, 3 model not listed.
"""
from __future__ import annotations

import argparse
import json
import os
import sys
import urllib.error
import urllib.request

DEFAULT_BASE = "https://www.prorouter.in/v1"
DEFAULT_MODEL = "deepseek-v4.1-flash"


def request(url: str, method: str = "GET", body: dict | None = None, key: str = "", timeout: float = 30.0):
    data = json.dumps(body).encode() if body is not None else None
    req = urllib.request.Request(url, data=data, method=method)
    req.add_header("Authorization", "Bearer " + key)
    req.add_header("Content-Type", "application/json")
    req.add_header("User-Agent", "prorouter-opencode-verify/1.0")
    with urllib.request.urlopen(req, timeout=timeout) as resp:  # noqa: S310 - https endpoint
        return resp.status, json.loads(resp.read().decode() or "{}")


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--base-url", default=os.environ.get("PROROUTER_BASE_URL", DEFAULT_BASE))
    parser.add_argument("--model", default=os.environ.get("PROROUTER_MODEL", DEFAULT_MODEL))
    parser.add_argument("--chat", action="store_true", help="also send a tiny chat completion")
    parser.add_argument("--timeout", type=float, default=30.0)
    args = parser.parse_args(argv)

    key = os.environ.get("PROROUTER_API_KEY", "").strip()
    if not key:
        print("FAIL: PROROUTER_API_KEY is not set.")
        print("  Set it first, e.g.  export PROROUTER_API_KEY=pro_sk_live_...  (Linux/macOS)")
        print("                       $env:PROROUTER_API_KEY = 'pro_sk_live_...'  (PowerShell)")
        return 1

    base = args.base_url.rstrip("/")
    print("Base URL : %s" % base)
    print("API key  : %s...%s (length %d)" % (key[:3], key[-2:], len(key)))

    try:
        status, payload = request(base + "/models", key=key, timeout=args.timeout)
    except urllib.error.HTTPError as exc:
        detail = ""
        try:
            detail = json.loads(exc.read().decode()).get("error", {}).get("message", "")
        except Exception:
            pass
        print("FAIL: GET /models returned HTTP %d %s" % (exc.code, detail))
        return 2 if exc.code in (401, 403) else 1
    except Exception as exc:  # noqa: BLE001
        print("FAIL: could not reach %s (%s)" % (base, exc))
        return 1

    models = [m.get("id") for m in payload.get("data", []) if isinstance(m, dict)]
    print("Models  : %d listed" % len(models))
    listed = args.model in models
    if models and not listed:
        print("NOTE    : '%s' is not in the public model list; it may still work." % args.model)
        print("          Pick one from the list or check https://www.prorouter.in/models")
    elif models:
        print("Model   : '%s' found in the model list." % args.model)

    if not args.chat:
        print("OK      : connection and model listing verified (no auth errors).")
        return 0 if (listed or not models) else 3

    body = {
        "model": args.model,
        "messages": [{"role": "user", "content": "Reply with exactly: OK"}],
        "max_tokens": 16,
    }
    try:
        status, payload = request(base + "/chat/completions", method="POST", body=body, key=key, timeout=args.timeout)
    except urllib.error.HTTPError as exc:
        detail = ""
        try:
            detail = json.loads(exc.read().decode()).get("error", {}).get("message", "")
        except Exception:
            pass
        print("FAIL: POST /chat/completions returned HTTP %d %s" % (exc.code, detail))
        return 2 if exc.code in (401, 403) else 1
    except Exception as exc:  # noqa: BLE001
        print("FAIL: chat request failed (%s)" % exc)
        return 1

    content = ""
    choices = payload.get("choices") or []
    if choices:
        content = (choices[0].get("message") or {}).get("content") or ""
    print("Chat    : %r" % content[:80])
    print("Usage   : %s" % payload.get("usage"))
    print("OK      : ProRouter is reachable and accepted a chat completion.")
    return 0


if __name__ == "__main__":
    sys.exit(main())