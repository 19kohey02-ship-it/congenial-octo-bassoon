#!/usr/bin/env python3
"""
Stock Price Tracker using Yahoo Finance
銘柄コードを入力して時系列データを取得するアプリ
"""

import sys
import yfinance as yf
import pandas as pd


def get_stock_history(ticker: str, period: str = "1mo", interval: str = "1d") -> pd.DataFrame:
    """
    指定した銘柄の時系列データを取得する

    Args:
        ticker: 銘柄コード (例: AAPL, 7203.T)
        period: 取得期間 (1d, 5d, 1mo, 3mo, 6mo, 1y, 2y, 5y, 10y, ytd, max)
        interval: データ間隔 (1m, 2m, 5m, 15m, 30m, 60m, 90m, 1h, 1d, 5d, 1wk, 1mo, 3mo)

    Returns:
        時系列データのDataFrame
    """
    stock = yf.Ticker(ticker)
    hist = stock.history(period=period, interval=interval)
    return hist


def display_stock_info(ticker: str) -> None:
    """銘柄の基本情報を表示する"""
    stock = yf.Ticker(ticker)
    info = stock.info

    print(f"\n{'='*50}")
    print(f"銘柄情報: {ticker}")
    print(f"{'='*50}")

    name = info.get("longName") or info.get("shortName") or "N/A"
    print(f"会社名      : {name}")
    print(f"通貨        : {info.get('currency', 'N/A')}")
    print(f"取引所      : {info.get('exchange', 'N/A')}")
    print(f"現在値      : {info.get('currentPrice') or info.get('regularMarketPrice', 'N/A')}")
    print(f"時価総額    : {info.get('marketCap', 'N/A')}")


def display_history(hist: pd.DataFrame, ticker: str, period: str) -> None:
    """時系列データを表示する"""
    if hist.empty:
        print(f"[エラー] {ticker} のデータが見つかりませんでした。銘柄コードを確認してください。")
        return

    print(f"\n{'='*50}")
    print(f"時系列データ: {ticker} ({period})")
    print(f"{'='*50}")
    print(f"{'日付':<15} {'始値':>10} {'高値':>10} {'安値':>10} {'終値':>10} {'出来高':>15}")
    print("-" * 70)

    for date, row in hist.iterrows():
        date_str = str(date)[:10]
        print(
            f"{date_str:<15} "
            f"{row['Open']:>10.2f} "
            f"{row['High']:>10.2f} "
            f"{row['Low']:>10.2f} "
            f"{row['Close']:>10.2f} "
            f"{int(row['Volume']):>15,}"
        )

    print(f"\n合計 {len(hist)} 件のデータ")

    # 統計情報
    print(f"\n--- 統計情報 ---")
    print(f"期間最高値  : {hist['High'].max():.2f}")
    print(f"期間最安値  : {hist['Low'].min():.2f}")
    print(f"平均終値    : {hist['Close'].mean():.2f}")
    print(f"終値変化率  : {((hist['Close'].iloc[-1] / hist['Close'].iloc[0]) - 1) * 100:.2f}%")


def select_period() -> tuple[str, str]:
    """期間とインターバルをユーザーが選択する"""
    periods = {
        "1": ("5d",  "1d",  "直近5日間"),
        "2": ("1mo", "1d",  "直近1ヶ月"),
        "3": ("3mo", "1d",  "直近3ヶ月"),
        "4": ("6mo", "1d",  "直近6ヶ月"),
        "5": ("1y",  "1wk", "直近1年"),
        "6": ("5y",  "1mo", "直近5年"),
        "7": ("max", "1mo", "全期間"),
    }

    print("\n取得期間を選択してください:")
    for key, (_, _, label) in periods.items():
        print(f"  {key}: {label}")

    while True:
        choice = input("選択 (デフォルト: 2) > ").strip()
        if choice == "":
            choice = "2"
        if choice in periods:
            period, interval, label = periods[choice]
            print(f"選択: {label}")
            return period, interval
        print("無効な選択です。1〜7の数字を入力してください。")


def main() -> None:
    print("=" * 50)
    print("  株価時系列トラッカー (Yahoo Finance)")
    print("=" * 50)
    print("終了するには 'q' または 'quit' を入力してください。")

    while True:
        print()
        ticker = input("銘柄コードを入力してください (例: AAPL, 7203.T) > ").strip().upper()

        if ticker in ("Q", "QUIT", "EXIT"):
            print("終了します。")
            break

        if not ticker:
            print("銘柄コードを入力してください。")
            continue

        period, interval = select_period()

        print(f"\n{ticker} のデータを取得中...")

        try:
            display_stock_info(ticker)
            hist = get_stock_history(ticker, period=period, interval=interval)
            display_history(hist, ticker, period)
        except Exception as e:
            print(f"[エラー] データの取得に失敗しました: {e}")

        print()
        cont = input("別の銘柄を検索しますか? (y/n, デフォルト: y) > ").strip().lower()
        if cont in ("n", "no"):
            print("終了します。")
            break


if __name__ == "__main__":
    main()
