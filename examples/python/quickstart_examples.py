"""Quickstart examples for Social Hunter REST API v1 across multiple platforms.

1. Public schema inspection works WITHOUT an API key:
   python examples/python/quickstart_examples.py

2. Paid extraction requires SH_API_KEY env var:
   SH_API_KEY=sh_live_xxx python examples/python/quickstart_examples.py --run
"""

from __future__ import annotations

import os
import sys

from social_hunter_client import SocialHunterClient


def main() -> None:
    client = SocialHunterClient(api_key=os.getenv("SH_API_KEY", ""))

    # 1. Free public schema check (works with no API key)
    schema = client.get_schema("tiktok", "user_posts")
    print("[FREE SCHEMA] tiktok/user_posts -> fields:", [f["name"] for f in schema.get("fields", [])])

    if "--run" not in sys.argv:
        print("\nPass --run with SH_API_KEY=sh_live_... to execute live extractions.")
        return

    # 2. Check USD balance
    acc = client.get_account()["account"]
    print(f"[ACCOUNT] Balance: {acc['balance_formatted']} | Requests: {acc['api_key']['requests_count']}")

    # 3. Example: Instagram hashtag posts -> JSON
    ig = client.extract("instagram", "hashtag_posts", {"keyword": "ai"})
    print(f"[INSTAGRAM] Extracted {len(ig.get('rows', []))} rows | Billed: ${ig.get('billed_usd', 0)}")

    # 4. Example: Save Douyin or TikTok results directly as Excel (.xlsx)
    out = client.export_file("tiktok", "hashtag_posts", {"keyword": "fitness"}, "tiktok_fitness.xlsx", fmt="xlsx")
    print(f"[XLSX SAVED] {out.resolve()}")


if __name__ == "__main__":
    main()
