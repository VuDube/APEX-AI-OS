#!/usr/bin/env python3
"""APEX provider verifier — BYOK probe (user-side tool).

Calls a provider's model-list endpoint with YOUR key (read from an environment
variable, never accepted as a CLI argument) and reports the outcome class.
This tool performs exactly one real HTTP call, prints no secret material, and
records nothing. Verification evidence for providers/catalog.json must be
produced by a human running this tool and recording the result — the tool
itself never writes to the catalogue.

Usage:
  export MY_KEY_ENV_VAR=...            # your key, set by you
  python3 tools/provider-verifier/verify_provider.py \
      --base-url https://api.example/v1 \
      --key-env MY_KEY_ENV_VAR [--timeout 15]

Exit codes: 0 reachable+authorised; 3 auth failure; 4 quota/blocked;
5 unreachable/timeout; 2 usage error.
"""
from __future__ import annotations

import argparse
import json
import os
import sys
import urllib.error
import urllib.request


def classify(http_error: urllib.error.HTTPError) -> tuple[str, int]:
    code = http_error.code
    if code in (401, 403):
        return "auth-failed (401/403) — check key validity and scopes", 3
    if code == 429:
        return "rate-limited/quota (429) — endpoint reachable, capacity restricted", 4
    if code in (402,):
        return "payment-required (402) — endpoint reachable, billing required", 4
    return f"http-error ({code})", 5


def main(argv: list[str] | None = None) -> int:
    ap = argparse.ArgumentParser(description="BYOK provider probe")
    ap.add_argument("--base-url", required=True, help="provider API base, https:// only")
    ap.add_argument("--key-env", required=True, help="env var holding your key")
    ap.add_argument("--timeout", type=int, default=15)
    args = ap.parse_args(argv)

    if not args.base_url.startswith("https://"):
        print("error: base-url must be https://", file=sys.stderr)
        return 2
    key = os.environ.get(args.key_env, "")
    if not key:
        print(f"error: environment variable {args.key_env} is not set", file=sys.stderr)
        return 2

    url = args.base_url.rstrip("/") + "/models"
    req = urllib.request.Request(url, headers={
        "Authorization": f"Bearer {key}",
        "User-Agent": "APEX-AI-OS-provider-verifier/1.0",
    })
    try:
        with urllib.request.urlopen(req, timeout=args.timeout) as resp:
            body = json.loads(resp.read().decode("utf-8", errors="replace"))
            models = body.get("data") if isinstance(body, dict) else body
            count = len(models) if isinstance(models, list) else 0
            ids = []
            if isinstance(models, list):
                for m in models[:10]:
                    if isinstance(m, dict) and m.get("id"):
                        ids.append(str(m["id"]))
                    elif isinstance(m, str):
                        ids.append(m)
            print(f"REACHABLE+AUTHORISED {url}")
            print(f"models reported: {count}")
            if ids:
                print("first model ids: " + ", ".join(ids))
            print("record this result with date+time in providers/catalog.json only if you accept the provider's terms.")
            return 0
    except urllib.error.HTTPError as e:
        msg, code = classify(e)
        print(f"RESULT: {msg}")
        return code
    except (urllib.error.URLError, TimeoutError, OSError) as e:
        print(f"RESULT: unreachable/timeout — {type(e).__name__}")
        return 5


if __name__ == "__main__":
    sys.exit(main())
