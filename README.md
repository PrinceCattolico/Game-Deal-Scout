# PC Game Deal & Price-History Scout

A **Python + SQL** deal tracker that ingests live PC game discounts from the **keyless CheapShark Public API** into a local SQLite price-history warehouse, using SQL window functions (`MIN() OVER`, `LAG()`, `ROW_NUMBER()`) to distinguish **true all-time lows** from recycled discounts.

> **100% Keyless & Public-Safe:** No API keys are required to sync live deals. Optional webhook settings belong only in your gitignored `.env`.

---

## Features

- **Keyless Live Sync (`deal_scout/fetcher.py`):** Pulls live store catalogs and discounted PC games from Steam, GOG, Humble Store, GreenManGaming, Fanatical, and more using Python's built-in HTTP client.
- **Time-Series SQL Warehouse (`sql/schema.sql`):** Stores every fetch as an immutable price snapshot so you build your own historical price tracker over time.
- **SQL Window-Function Analytics (`sql/analytics.sql`):**
  - `v_latest_deals` view computes tracked `historical_low`, `is_all_time_low`, and `price_delta` (`LAG()`)
  - Watchlist target matching with automatic alert logging (`watchlist_matches`)
  - Store-by-store discount & all-time-low leaderboard (`store_leaderboard`)
- **CLI + Flask Web Dashboard:** Filter deals by store/price/savings, toggle "All-Time Lows Only", manage watchlist targets, view inline SVG price history charts, and export CSV/JSON.

---

## Quick Start

### 1. Clone the repository & set up a virtual environment

```bash
git clone https://github.com/PrinceCattolico/pc-game-deal-scout.git
cd pc-game-deal-scout

python -m venv .venv
# Windows (PowerShell):
.venv\Scripts\Activate.ps1
# macOS / Linux:
# source .venv/bin/activate

pip install -r requirements.txt
```

### 2. Initialize & seed demo price history (or sync live immediately)

```bash
python -m deal_scout init
python -m deal_scout seed

# Or pull fresh live deals from CheapShark (no API key needed!):
python -m deal_scout sync --limit 40 --max-price 30
```

### 3. Explore via CLI

```bash
# Show current deals under $15 at all-time lows
python -m deal_scout deals --max-price 15 --atl

# Add a game to your watchlist and check target alerts
python -m deal_scout watch "Hollow Knight" --target-price 8.00 --notes "Must-play"
python -m deal_scout alerts

# View store comparison leaderboard
python -m deal_scout stores

# Inspect price history snapshots for a game_id
python -m deal_scout history 218889

# Export latest deals to CSV
python -m deal_scout export --out exports/game_deals.csv
```

### 4. Launch the Flask Web Dashboard

```bash
python -m deal_scout web
# Open http://127.0.0.1:5002 in your browser
```

---

## Configuration & Secret Safety

- Copy `.env.example` to `.env` only if you want to customize database paths or add an optional private webhook URL.
- `.env` and `data/*.db` are ignored in `.gitignore` so personal watchlists and private webhooks are never committed.

---

## Running Tests

```bash
python -m unittest discover -s tests -v
```

## License

MIT — see [LICENSE](LICENSE).
