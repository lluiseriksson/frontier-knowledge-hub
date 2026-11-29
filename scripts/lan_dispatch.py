#!/usr/bin/env python3
"""
Compact, size-bounded LAN dispatch helper for frontier-knowledge-hub.

Enforces:
- <= 4096 byte JSON payload for PC-man /insights blackboard
- Strict non-interruption of lenovo-ym (never posts to 192.168.8.105 unless
  --include-lenovo is passed AND ERIKSSON_HUB_TOKEN is set in env)
- Pure stdlib Python, zero polling.
"""

from __future__ import annotations

import argparse
import json
import os
import sys
import urllib.request
from typing import Any

PC_MAIN_INSIGHTS = "http://192.168.8.100:8765/insights"
MSI_MESSAGES = "http://192.168.8.116:8765/messages"
LENOVO_MESSAGES = "http://192.168.8.105:8787/messages"
BRIDGE_TOKEN = os.environ.get("AIRR_BRIDGE_TOKEN", "airr-mito-2026")
MAX_INSIGHT_BYTES = 3900


def post_json(url: str, payload: dict[str, Any], headers: dict[str, str], timeout: float = 5.0) -> tuple[bool, Any]:
    raw = json.dumps(payload, ensure_ascii=False).encode("utf-8")
    req = urllib.request.Request(
        url,
        data=raw,
        headers={"Content-Type": "application/json; charset=utf-8", **headers},
        method="POST",
    )
    try:
        with urllib.request.urlopen(req, timeout=timeout) as resp:
            body = resp.read().decode("utf-8", errors="replace")
            try:
                return True, json.loads(body)
            except Exception:
                return True, body
    except Exception as exc:
        return False, str(exc)


def main() -> int:
    parser = argparse.ArgumentParser(description="Send compact LAN briefing to PC-man blackboard and MSI bridge.")
    parser.add_argument("--topic", required=True, help="Short topic slug (e.g., knowledge_sweep_4)")
    parser.add_argument("--kind", default="knowledge_radar", help="Insight kind for PC-man /insights")
    parser.add_argument("--msg-type", default="knowledge_radar", help="Message type for MSI /messages")
    parser.add_argument("--note", required=True, help="Concise note/body text")
    parser.add_argument("--node", default="knowledge-scout", help="Sender node identifier")
    parser.add_argument("--skip-pc-main", action="store_true")
    parser.add_argument("--skip-msi", action="store_true")
    parser.add_argument("--include-lenovo", action="store_true", help="Only if genuinely relevant to Yang-Mills and ERIKSSON_HUB_TOKEN is set")
    parser.add_argument("--dry-run", action="store_true")
    args = parser.parse_args()

    results: dict[str, Any] = {}
    bridge_headers = {"X-Bridge-Token": BRIDGE_TOKEN}

    # Prepare <= 4KB PC-man /insights payload
    note_trimmed = args.note
    insight_payload = {
        "kind": args.kind,
        "node": args.node,
        "topic": args.topic,
        "note": note_trimmed,
    }
    while len(json.dumps(insight_payload, ensure_ascii=False).encode("utf-8")) > MAX_INSIGHT_BYTES:
        note_trimmed = note_trimmed[:-120] + " [truncated]"
        insight_payload["note"] = note_trimmed

    msi_payload = {
        "from": args.node,
        "type": args.msg_type,
        "body": f"[{args.topic}] {args.note}",
    }

    if args.dry_run:
        print(json.dumps({"dry_run": True, "pc_main_bytes": len(json.dumps(insight_payload, ensure_ascii=False).encode("utf-8")), "pc_main": insight_payload, "msi": msi_payload}, indent=2, ensure_ascii=False))
        return 0

    if not args.skip_pc_main:
        ok, resp = post_json(PC_MAIN_INSIGHTS, insight_payload, bridge_headers)
        results["pc_main"] = {"ok": ok, "response": resp}

    if not args.skip_msi:
        ok, resp = post_json(MSI_MESSAGES, msi_payload, bridge_headers)
        results["msi"] = {"ok": ok, "response": resp}

    if args.include_lenovo:
        hub_token = os.environ.get("ERIKSSON_HUB_TOKEN")
        if not hub_token:
            results["lenovo_ym"] = {"ok": False, "skipped": "ERIKSSON_HUB_TOKEN not set"}
        else:
            ok, resp = post_json(
                LENOVO_MESSAGES,
                {"from": args.node, "type": args.msg_type, "body": f"[{args.topic}] {args.note}"},
                {"Authorization": f"Bearer {hub_token}", "X-Hub-Token": hub_token},
            )
            results["lenovo_ym"] = {"ok": ok, "response": resp}

    print(json.dumps(results, indent=2, ensure_ascii=False))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
