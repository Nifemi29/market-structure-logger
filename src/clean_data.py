"""Cleaning and standardization module.

This module keeps only the core OHLCV columns and ensures Date handling
is clean for downstream feature engineering.
"""

import pandas as pd


def clean_market_data(df: pd.DataFrame) -> pd.DataFrame:
    """Clean raw market data into a standardized OHLCV format."""
    clean_df = df.copy()

    # Flatten columns if yfinance returns a MultiIndex.
    if isinstance(clean_df.columns, pd.MultiIndex):
        clean_df.columns = clean_df.columns.get_level_values(0)

    # Keep only required columns. This removes extras like 'Adj Close'.
    required_columns = ["Open", "High", "Low", "Close", "Volume"]
    clean_df = clean_df[required_columns]

    # Ensure Date index is proper datetime and timezone-naive.
    clean_df.index = pd.to_datetime(clean_df.index)
    clean_df.index = clean_df.index.tz_localize(None)
    clean_df.index.name = "Date"

    # Ensure chronological order.
    clean_df = clean_df.sort_index()
    return clean_df
