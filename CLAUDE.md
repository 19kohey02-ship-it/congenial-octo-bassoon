# congenial-octo-bassoon

This repository contains two standalone apps:

1. **Stock Tracker** (`stock_tracker.py`) — Interactive CLI that fetches historical OHLCV data for any Yahoo Finance ticker symbol.
2. **Clock App** (`clock.html`) — Standalone browser clock with analog + digital display and timezone selector. No server or installation required.

---

## Setup

**Requirements:** Python 3.10+

```bash
pip install -r requirements.txt
```

Dependencies:
- `yfinance>=0.2.36` — Yahoo Finance data fetching
- `pandas>=2.0.0` — Data manipulation and display

The clock app requires no installation.

---

## Running the Stock Tracker

```bash
python stock_tracker.py
```

The app prompts for a ticker symbol (e.g. `AAPL` for Apple, `7203.T` for Toyota), then asks you to select a time period:

| Option | Period   |
|--------|----------|
| 1      | 5 days   |
| 2      | 1 month  |
| 3      | 3 months |
| 4      | 6 months |
| 5      | 1 year   |
| 6      | 5 years  |
| 7      | All time |

It prints a formatted OHLCV table with period statistics. Enter `q` to quit.

---

## Running the Clock App

Open `clock.html` directly in any web browser — no server needed:

```bash
# Linux
xdg-open clock.html

# macOS
open clock.html

# Windows
start clock.html
```

Features:
- Analog clock face with smooth-sweep second hand
- Digital time (`HH:MM:SS`)
- Full date display
- Timezone selector: Tokyo / UTC / New York / London

---

## Project Structure

```
.
├── CLAUDE.md          # This file
├── requirements.txt   # Python dependencies
├── stock_tracker.py   # Stock price tracker CLI
└── clock.html         # Standalone clock app
```
