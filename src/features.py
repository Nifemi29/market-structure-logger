"""Feature engineering module.

Contains trend-structure and additional ML-friendly features.
"""

import numpy as np
import pandas as pd


def add_trend_structure_features(df: pd.DataFrame, lookback: int = 5) -> pd.DataFrame:
    """Add HH/HL/LH/LL and Trend columns using rolling/shift logic."""
    out = df.copy()

    # shift(1): compare with prior candles only (prevents look-ahead leakage).
    prev_high_max = out["High"].shift(1).rolling(window=lookback).max()
    prev_low_max = out["Low"].shift(1).rolling(window=lookback).max()
    prev_high_min = out["High"].shift(1).rolling(window=lookback).min()
    prev_low_min = out["Low"].shift(1).rolling(window=lookback).min()

    out["Higher_High"] = out["High"] > prev_high_max
    out["Higher_Low"] = out["Low"] > prev_low_max
    out["Lower_High"] = out["High"] < prev_high_min
    out["Lower_Low"] = out["Low"] < prev_low_min

    uptrend = out["Higher_High"] & out["Higher_Low"]
    downtrend = out["Lower_High"] & out["Lower_Low"]
    out["Trend"] = np.select([uptrend, downtrend], ["Uptrend", "Downtrend"], default="Sideways")

    return out


def add_additional_features(df: pd.DataFrame, lookback: int = 5) -> pd.DataFrame:
    """Add extra numeric features for ML workflows."""
    out = df.copy()
    out["Daily_Return_Percent"] = out["Close"].pct_change() * 100
    out["Candle_Range"] = out["High"] - out["Low"]
    out["Volatility_5D"] = out["Daily_Return_Percent"].rolling(window=lookback).std()
    out["Rolling_Mean_Close_5D"] = out["Close"].rolling(window=lookback).mean()
    return out
