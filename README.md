# Game-Deal-Scout

[![Tests](https://github.com/PrinceCattolico/Game-Deal-Scout/actions/workflows/tests.yml/badge.svg)](https://github.com/PrinceCattolico/Game-Deal-Scout/actions/workflows/tests.yml)
![Python 3.11+](https://img.shields.io/badge/Python-3.11%2B-3776AB?logo=python&logoColor=white)
![SQLite](https://img.shields.io/badge/SQL-SQLite-003B57?logo=sqlite&logoColor=white)
![License: MIT](https://img.shields.io/badge/License-MIT-111111)
[![Open in GitHub Codespaces](https://github.com/codespaces/badge.svg)](https://codespaces.new/PrinceCattolico/Game-Deal-Scout)

A Python and SQLite PC game deal tracker that ingests CheapShark listings as immutable price snapshots and uses SQL window functions (`MIN() OVER`, `LAG()`, `ROW_NUMBER()`) to flag real all-time lows.

![Game-Deal-Scout Dashboard](docs/dashboard.png)

## What It Does

- **CheapShark ingestion (`deal_scout/fetcher.py`):** Pulls store catalogs and current sales across Steam, GOG, Humble Store, GreenManGaming, Fanatical, and more using Python's standard library HTTP client.
- **Time-series price log (`sql/schema.sql`):** Appends every sync to `price_snapshots` so you accumulate historical pricing over time.
- **Window-function analytics (`sql/analytics.sql`):** Computes `historical_low`, `is_all_time_low`, and `price_delta` in `v_latest_deals`, checks watchlist price targets, and builds a store discount leaderboard.
- **CLI, Flask UI & daily alerts:** Filter deals, inspect inline SVG price-history charts, export CSV/JSON, or run scheduled daily digests via GitHub Actions.

## Quick Start

```bash
git clone https://github.com/PrinceCattolico/Game-Deal-Scout.git
cd Game-Deal-Scout

python -m venv .venv
# Windows (PowerShell):
.venv\Scripts\Activate.ps1
# macOS / Linux:
# source .venv/bin/activate

pip install -r requirements.txt
```

Initialize and load sample multi-date history (or sync live immediately):

```bash
python -m deal_scout init
python -m deal_scout seed

# Pull live deals from CheapShark
python -m deal_scout sync --limit 40 --max-price 30
```

### CLI Usage

```bash
# Deals under $15 at tracked all-time lows
python -m deal_scout deals --max-price 15 --atl

# Add a watchlist target and check hits
python -m deal_scout watch "Hollow Knight" --target-price 8.00
python -m deal_scout alerts

# Store comparison leaderboard
python -m deal_scout stores

# Snapshot history for a specific game_id
python -m deal_scout history 218889

# Export latest deals to CSV
python -m deal_scout export --out exports/game_deals.csv
```

### Web Dashboard

```bash
python -m deal_scout web
# http://127.0.0.1:5002
```

### Daily Discord Alerts (GitHub Actions)

`.github/workflows/daily-alerts.yml` runs `python -m deal_scout.notify` daily at `14:00 UTC` (and supports manual triggers in the **Actions** tab). To receive Discord notifications, add `DISCORD_WEBHOOK_URL` under **Settings → Secrets and variables → Actions**.

## Configuration

Copy `.env.example` to `.env` to override `DEAL_SCOUT_DB_PATH`, `FLASK_PORT`, or `DISCORD_WEBHOOK_URL`.

## Tests

```bash
python -m unittest discover -s tests -v
```

## License

MIT — see [LICENSE](LICENSE).
