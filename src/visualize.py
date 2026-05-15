"""Visualization module.

Contains matplotlib charting for close price and ICC event markers.
"""

import matplotlib.pyplot as plt
import pandas as pd


def plot_icc_events(df: pd.DataFrame) -> None:
    """Plot close price and ICC event markers in a beginner-friendly chart."""
    plt.figure(figsize=(14, 7))
    plt.plot(df.index, df["Close"], label="BTC/USD Close", color="steelblue", linewidth=1.5)

    indication_points = df[df["Indication"]]
    correction_points = df[df["Correction"]]
    continuation_points = df[df["Continuation"]]

    plt.scatter(indication_points.index, indication_points["Close"], label="Indication", color="orange", marker="^", s=70, zorder=3)
    plt.scatter(correction_points.index, correction_points["Close"], label="Correction", color="purple", marker="o", s=55, zorder=3)
    plt.scatter(continuation_points.index, continuation_points["Close"], label="Continuation", color="green", marker="*", s=120, zorder=4)

    plt.title("BTC/USD Close Price with ICC Event Markers", fontsize=14)
    plt.xlabel("Date")
    plt.ylabel("Price (USD)")
    plt.legend()
    plt.grid(alpha=0.25)
    plt.tight_layout()
    plt.show()
