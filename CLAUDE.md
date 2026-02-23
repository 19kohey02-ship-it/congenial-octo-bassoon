# CLAUDE.md

This file provides guidance for AI assistants working in this repository.

## Project Overview

**Stock Price Tracker** (株価時系列トラッカー) is a single-file Python CLI application that fetches and displays historical stock price data from Yahoo Finance. Users enter a ticker symbol and select a time period; the app prints company info, a formatted OHLCV table, and summary statistics.

The UI text is written in Japanese. Code identifiers and comments are in English.

## Repository Structure

```
congenial-octo-bassoon/
├── stock_tracker.py   # Entire application — entry point and all logic
└── requirements.txt   # Runtime dependencies (yfinance, pandas)
```

There are no subdirectories, no test suite, no CI configuration, and no build tooling beyond `pip`.

## Setup

```bash
pip install -r requirements.txt
```

Python 3.10+ is required (the code uses `tuple[str, str]` return-type syntax introduced in 3.9, and `match`/`case` patterns are absent but the union syntax style assumes ≥3.10 is conventional).

## Running the Application

```bash
python3 stock_tracker.py
# or, if the file is executable:
./stock_tracker.py
```

The app is fully interactive; there are no CLI flags or arguments.

**Typical session flow:**
1. Prompt for a ticker symbol (e.g., `AAPL`, `7203.T` for Toyota on TSE)
2. Prompt for a period selection (1–7, default 2 = last 1 month)
3. Fetch and display company info + OHLCV table + statistics
4. Offer to search another ticker
5. Exit on `q`, `quit`, or `exit` (case-insensitive)

## Key Functions (`stock_tracker.py`)

| Function | Signature | Purpose |
|---|---|---|
| `get_stock_history` | `(ticker, period, interval) -> pd.DataFrame` | Fetches raw OHLCV data via `yf.Ticker.history()` |
| `display_stock_info` | `(ticker) -> None` | Prints company name, currency, exchange, price, market cap |
| `display_history` | `(hist, ticker, period) -> None` | Renders the OHLCV table and period statistics |
| `select_period` | `() -> tuple[str, str]` | Interactive menu; returns `(period, interval)` strings |
| `main` | `() -> None` | Top-level REPL loop |

### Period/Interval Mappings

| Choice | Period | Interval | Label |
|---|---|---|---|
| 1 | `5d` | `1d` | 直近5日間 |
| 2 | `1mo` | `1d` | 直近1ヶ月 (default) |
| 3 | `3mo` | `1d` | 直近3ヶ月 |
| 4 | `6mo` | `1d` | 直近6ヶ月 |
| 5 | `1y` | `1wk` | 直近1年 |
| 6 | `5y` | `1mo` | 直近5年 |
| 7 | `max` | `1mo` | 全期間 |

## Dependencies

| Package | Version Constraint | Role |
|---|---|---|
| `yfinance` | `>=0.2.36` | Yahoo Finance data client |
| `pandas` | `>=2.0.0` | DataFrame for OHLCV data |

No other runtime dependencies. Standard library modules used: `sys`.

## Code Conventions

- **Type hints** on all function signatures.
- **Docstrings** in Japanese for user-facing descriptions; inline comments in English.
- **Error handling**: a single broad `except Exception` in `main()` catches network/data failures and prints a Japanese error message. Individual functions do not raise custom exceptions.
- **Output formatting**: fixed-width columns using f-string alignment (`:<15`, `:>10`, etc.). Separator lines are 50 or 70 characters of `=` or `-`.
- **No global state**: all data flows through function arguments and return values.

## Development Guidelines for AI Assistants

### What to preserve
- The interactive REPL structure in `main()` — do not convert to argument-parsing without being asked.
- Japanese UI strings — do not translate them to English unless explicitly requested.
- The `requirements.txt` pin style (`>=`) rather than exact pins.

### Adding features
- Keep new logic in clearly named functions with type hints and a Japanese docstring.
- If the file grows significantly, consider splitting into modules (e.g., `fetcher.py`, `display.py`, `cli.py`), but do not do this proactively.

### Testing
There is currently no test suite. If adding tests:
- Use `pytest` and place tests in a `tests/` directory.
- Mock `yf.Ticker` and its `.history()` / `.info` attributes to avoid live network calls.
- Add `pytest` to a `requirements-dev.txt` (keep it separate from `requirements.txt`).

### Linting / Formatting
No linter or formatter is configured. When editing Python files, follow PEP 8. If adding tooling, prefer `ruff` (linting + formatting) and add configuration to a `pyproject.toml`.

### Git Workflow
- The active development branch is `claude/claude-md-mlz7ps5vmsg6vjzm-k16N2`.
- Commit messages should be in English and describe the change concisely (imperative mood, ≤72 characters for the subject line).
- Push with `git push -u origin <branch-name>`.

## External Data Dependency

All stock data is fetched live from Yahoo Finance at runtime. There is no caching or offline mode. Expect failures for:
- Invalid ticker symbols (app prints a Japanese error and continues).
- Network timeouts or Yahoo Finance API rate limits (caught by the broad `except` in `main()`).
- Tickers that return empty DataFrames — `display_history` handles this with an early return and error message.
