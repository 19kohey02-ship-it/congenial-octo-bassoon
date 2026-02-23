# CLAUDE.md

This file provides guidance for AI assistants working in this repository.

## Project Overview

A command-line stock price tracker that fetches historical OHLCV data from Yahoo Finance and displays it in a formatted table with statistics. The interface and documentation are written in Japanese.

**Entry point**: `python stock_tracker.py`

## Repository Structure

```
congenial-octo-bassoon/
├── stock_tracker.py   # Single application file (143 lines)
├── requirements.txt   # Python dependencies
└── CLAUDE.md          # This file
```

## Tech Stack

- **Language**: Python 3 (requires 3.9+ for `tuple[str, str]` built-in generic syntax)
- **yfinance** (>=0.2.36): Fetches stock data from Yahoo Finance — no API key required
- **pandas** (>=2.0.0): DataFrame manipulation for time series data

## Setup and Running

```bash
pip install -r requirements.txt
python stock_tracker.py
```

The app runs as an interactive CLI loop. Exit by entering `q`, `quit`, or `exit` at the ticker prompt, or `n`/`no` at the continue prompt.

## Code Architecture

All logic lives in `stock_tracker.py` with a clear functional separation:

| Function | Responsibility |
|---|---|
| `main()` | Interactive loop — handles ticker input, period selection, data fetch, continuation |
| `get_stock_history(ticker, period, interval)` | Fetches historical OHLCV DataFrame via `yf.Ticker` |
| `display_stock_info(ticker)` | Prints company metadata (name, currency, exchange, price, market cap) |
| `display_history(hist, ticker, period)` | Formats and prints OHLCV table plus period statistics |
| `select_period()` | Interactive menu mapping user choice (1–7) to `(period, interval)` tuple |

**Data flow**:
```
User input (ticker) → select_period() → get_stock_history() → display_stock_info() + display_history() → loop or exit
```

## Key Conventions

- **Type hints** on all function signatures (Python 3 style, including `pd.DataFrame` and `tuple[str, str]`)
- **Japanese docstrings** — all docstrings, UI prompts, column headers, and error messages are in Japanese
- **f-strings** with explicit alignment formatters (e.g., `f"{row['Close']:>10.2f}"`, `f"{int(row['Volume']):>15,}"`)
- **Functional, not OOP** — no classes; each function has a single responsibility
- **Error handling** at the `main()` loop level via a broad `except Exception` catch that prints a Japanese error message and continues
- **Sensible defaults**: period defaults to `"1mo"` (option 2), continuation defaults to `"y"`
- **Ticker normalization**: input is `.upper()`-ed before use

## Supported Ticker Formats

- US stocks: `AAPL`, `MSFT`, `GOOGL`
- Japanese stocks (TSE): `7203.T` (Toyota), `9984.T` (SoftBank)
- Any symbol supported by Yahoo Finance

## Period / Interval Mappings

| Menu option | period | interval | Label |
|---|---|---|---|
| 1 | 5d | 1d | 直近5日間 |
| 2 (default) | 1mo | 1d | 直近1ヶ月 |
| 3 | 3mo | 1d | 直近3ヶ月 |
| 4 | 6mo | 1d | 直近6ヶ月 |
| 5 | 1y | 1wk | 直近1年 |
| 6 | 5y | 1mo | 直近5年 |
| 7 | max | 1mo | 全期間 |

## Development Notes

- **No linting or formatting tools** are configured. Follow PEP 8 and match existing style.
- **No test suite** exists. Testing is manual and interactive.
- **No CI/CD pipeline** is configured.
- **No environment variables or config files** are used — all defaults are hard-coded in the source.
- **No persistence layer** — data is fetched fresh on every run, nothing is cached or stored locally.
- The application requires network access to reach Yahoo Finance.

## When Making Changes

- Keep all user-visible strings, prompts, and error messages in Japanese to match the existing UX.
- Maintain type hints on any new or modified functions.
- The `get_stock_history` function is a thin wrapper; business logic should stay in the display/format functions.
- If adding dependencies, add them to `requirements.txt` with a minimum version constraint (`>=x.y.z`).
