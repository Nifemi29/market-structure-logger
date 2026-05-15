"""ICC strategy logic module.

Implements Indication -> Correction -> Continuation with simple state tracking.
"""

import numpy as np
import pandas as pd


def apply_icc_strategy(df: pd.DataFrame, lookback: int = 5) -> pd.DataFrame:
    """Add ICC event columns and setup completion flag."""
    out = df.copy()

    out["Indication"] = False
    out["Correction"] = False
    out["Continuation"] = False
    out["Indication_High"] = np.nan
    out["Indication_Low"] = np.nan

    prev_high_max = out["High"].shift(1).rolling(window=lookback).max()

    state = "search_indication"
    active_high = np.nan
    active_low = np.nan

    for i in range(len(out)):
        idx = out.index[i]
        cur_high = out.at[idx, "High"]
        cur_low = out.at[idx, "Low"]
        prev_trend = out["Trend"].iloc[i - 1] if i > 0 else "Sideways"

        prev_5_high = prev_high_max.iloc[i]
        breaks_prev_5_high = pd.notna(prev_5_high) and (cur_high > prev_5_high)

        if state == "search_indication":
            if breaks_prev_5_high and prev_trend == "Downtrend":
                out.at[idx, "Indication"] = True
                active_high = cur_high
                active_low = cur_low
                out.at[idx, "Indication_High"] = active_high
                out.at[idx, "Indication_Low"] = active_low
                state = "search_correction"

        elif state == "search_correction":
            prev_low = out["Low"].iloc[i - 1] if i > 0 else np.nan
            is_pullback = pd.notna(prev_low) and (cur_low < prev_low)
            holds_above_indication_low = cur_low > active_low

            if is_pullback and holds_above_indication_low:
                out.at[idx, "Correction"] = True
                state = "search_continuation"
            elif cur_low <= active_low:
                state = "search_indication"
                active_high = np.nan
                active_low = np.nan

        elif state == "search_continuation":
            if cur_high > active_high:
                out.at[idx, "Continuation"] = True
                state = "search_indication"
                active_high = np.nan
                active_low = np.nan
            elif cur_low <= active_low:
                state = "search_indication"
                active_high = np.nan
                active_low = np.nan

    out["Indication_High"] = out["Indication_High"].ffill()
    out["Indication_Low"] = out["Indication_Low"].ffill()

    out["ICC_Setup_Complete"] = out["Indication"] & out["Correction"] & out["Continuation"]
    return out
