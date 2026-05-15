"""Data download module for Market Structure Data Logger.

This file contains only the yfinance fetching step so beginners can learn
how to separate responsibilities into focused modules.
"""

import yfinance as yf


def fetch_btc_data(ticker: str = "BTC-USD", period: str = "1y", interval: str = "1d"):
    """Download BTC/USD candles from Yahoo Finance.

    Returns a pandas DataFrame with market columns and a date index.
    """
    return yf.download(
        ticker,
        period=period,
        interval=interval,
        auto_adjust=False,
        progress=False,
    )
