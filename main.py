"""Market Structure Data Logger - Modular Pipeline

This script runs the full BTC/USD workflow in a clean order:
1) Fetch raw data
2) Clean and standardize
3) Engineer features
4) Apply ICC strategy logic
5) Save outputs
6) Visualize ICC events
"""

from pathlib import Path

import pandas as pd

# Import project modules from src/
from src.clean_data import clean_market_data
from src.features import add_additional_features, add_trend_structure_features
from src.fetch_data import fetch_btc_data
from src.strategy import apply_icc_strategy
from src.visualize import plot_icc_events


DATA_FOLDER = Path("data")
RAW_FILE = DATA_FOLDER / "btc_usd_raw_1y_daily.csv"
CLEAN_FILE = DATA_FOLDER / "btc_usd_clean.csv"
FEATURE_FILE = DATA_FOLDER / "btc_usd_icc_features.csv"
LOOKBACK = 5


def main() -> None:
    """Run the complete modular pipeline."""
    print("[1/7] Fetching BTC/USD data...")
    raw_df = fetch_btc_data(ticker="BTC-USD", period="1y", interval="1d")

    if raw_df.empty:
        print("No data returned. Check internet connection or ticker symbol.")
        return

    DATA_FOLDER.mkdir(parents=True, exist_ok=True)

    print("[2/7] Saving raw CSV...")
    raw_df.reset_index().to_csv(RAW_FILE, index=False)

    print("[3/7] Cleaning and standardizing data...")
    clean_df = clean_market_data(raw_df)
    clean_df.to_csv(CLEAN_FILE)

    print("[4/7] Engineering trend structure features...")
    feature_df = add_trend_structure_features(clean_df, lookback=LOOKBACK)

    print("[5/7] Applying ICC strategy logic...")
    feature_df = apply_icc_strategy(feature_df, lookback=LOOKBACK)

    print("[6/7] Adding additional ML-friendly features...")
    feature_df = add_additional_features(feature_df, lookback=LOOKBACK)

    print("[7/7] Saving final feature dataset...")
    feature_df.to_csv(FEATURE_FILE)

    key_columns = [
        "Open", "High", "Low", "Close", "Volume",
        "Higher_High", "Higher_Low", "Lower_High", "Lower_Low", "Trend",
        "Indication", "Correction", "Continuation", "ICC_Setup_Complete",
        "Daily_Return_Percent", "Candle_Range", "Volatility_5D", "Rolling_Mean_Close_5D",
    ]
    print("\nPreview (first 25 rows):")
    print(feature_df[key_columns].head(25))

    print("\nCreating visualization...")
    plot_icc_events(feature_df)


if __name__ == "__main__":
    main()
