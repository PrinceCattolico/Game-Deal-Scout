"""Daily deal digest formatter and optional Discord webhook notifier."""

from __future__ import annotations

import json
import os
import sys
import urllib.error
import urllib.request
from pathlib import Path

from .config import load_env_file
from .db import ingest_deals, ingest_stores, run_named_query, seed_demo_data
from .fetcher import fetch_deals, fetch_stores


def format_digest(deals: list[dict], limit: int = 8) -> str:
    if not deals:
        return "No all-time-low PC deals found in this run."
    lines = ["**Game-Deal-Scout — Daily Top Deals**", ""]
    for d in deals[:limit]:
        lines.append(
            f"- **{d['title']}** — ${d['sale_price']:.2f} "
            f"(-{d['savings_pct']:.0f}% at {d['store_name']}, tracked low ${d['historical_low']:.2f})"
        )
    return "\n".join(lines)


def send_discord_webhook(webhook_url: str, message: str) -> None:
    payload = json.dumps({"content": message[:1950]}).encode("utf-8")
    req = urllib.request.Request(
        webhook_url,
        data=payload,
        headers={"Content-Type": "application/json", "User-Agent": "GameDealScout/1.0"},
        method="POST",
    )
    with urllib.request.urlopen(req, timeout=15) as resp:
        resp.read()


def run_daily_digest(db_path: str | Path | None = None, max_price: float = 20.0) -> int:
    load_env_file()
    try:
        ingest_stores(fetch_stores(), db_path)
        ingest_deals(fetch_deals(limit=40, max_price=max_price, min_steam_rating=75), db_path)
    except urllib.error.URLError as exc:
        print(f"Sync skipped ({exc}); using existing/seeded database.", file=sys.stderr)
        seed_demo_data(db_path)

    deals = run_named_query("all_time_lows", db_path)
    digest = format_digest(deals)
    print(digest)

    summary_path = os.environ.get("GITHUB_STEP_SUMMARY")
    if summary_path:
        Path(summary_path).write_text(digest + "\n", encoding="utf-8")

    webhook = os.environ.get("DISCORD_WEBHOOK_URL", "").strip()
    if webhook:
        send_discord_webhook(webhook, digest)
        print("Sent digest to Discord webhook.")
    return 0


if __name__ == "__main__":
    sys.exit(run_daily_digest())
