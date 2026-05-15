# Market Structure Data Logger

A Python-based financial data engineering pipeline that fetches BTC/USD price data, engineers market structure features, detects ICC trading setups, and exports a machine-learning-ready dataset.

---

## Overview

Before any predictive model can be built, raw market data must be transformed into structured, meaningful features. This project automates that process — it pulls real historical price data and applies price action logic to flag market structure events, producing a clean, engineered dataset ready for downstream Machine learning tasks.

This is a **feature engineering pipeline** — the foundational first step of any serious predictive model.

---

## Features

- Fetches live BTC/USD historical data using `yfinance`
- Cleans and standardizes raw OHLCV data with `pandas`
- Detects market structure events:
  - **Higher High (HH)** and **Higher Low (HL)**
  - **Lower High (LH)** and **Lower Low (LL)**
  - **Trend direction** classification (Uptrend / Downtrend)
- Identifies **ICC trading setups**:
  - **Indication** — first sign of a potential move
  - **Correction** — pullback phase
  - **Continuation** — trend resumes; setup complete
- Generates additional ML features (rolling metrics, volatility)
- Exports a fully engineered `.csv` dataset
- Visualizes BTC price with ICC signal markers using `matplotlib`

---

## Project Structure

```
market-structure-logger/
│
├── data/
│   ├── btc_usd_raw_1y_daily.csv       # Raw fetched data
│   ├── btc_usd_clean.csv              # Cleaned data
│   └── btc_usd_icc_features.csv       # Final engineered dataset
│
├── src/
│   ├── fetch_data.py                  # yfinance download logic
│   ├── clean_data.py                  # Data cleaning and standardization
│   ├── features.py                    # Feature engineering (HH/HL/LH/LL, rolling metrics)
│   ├── strategy.py                    # ICC logic (Indication, Correction, Continuation)
│   └── visualize.py                   # matplotlib chart generation
│
├── main.py                            # Pipeline orchestrator
├── requirements.txt                   # Project dependencies
├── README.md
└── .gitignore
```

---

## Installation

**1. Clone the repository**
```bash
git clone https://github.com/Nifemi29/market-structure-logger.git
cd market-structure-logger
```

**2. Create a virtual environment**
```bash
python -m venv venv
source venv/bin/activate        # Mac/Linux
venv\Scripts\activate           # Windows
```

**3. Install dependencies**
```bash
pip install -r requirements.txt
```

---

## Usage

Run the full pipeline:

```bash
python main.py
```

This will:
1. Fetch BTC/USD daily data (past 1 year)
2. Clean and standardize the data
3. Engineer all market structure features
4. Detect ICC setups
5. Export `data/btc_usd_icc_features.csv`
6. Display a visualization of BTC price with ICC markers

---

## Output

The exported CSV (`btc_usd_icc_features.csv`) contains engineered columns including:

| Column | Description |
|---|---|
| `Date` | Trading date |
| `Close` | Closing price |
| `Higher_High` | Boolean — day forms a Higher High |
| `Higher_Low` | Boolean — day forms a Higher Low |
| `Lower_High` | Boolean — day forms a Lower High |
| `Lower_Low` | Boolean — day forms a Lower Low |
| `Trend` | Classified trend direction |
| `Indication` | ICC Phase 1 signal |
| `Correction` | ICC Phase 2 signal |
| `Continuation` | ICC Phase 3 signal |
| `ICC_Setup_Complete` | Boolean — full ICC setup detected |

---

## Dependencies

```
yfinance
pandas
matplotlib
```

Install all with:
```bash
pip install -r requirements.txt
```

---

## Roadmap

- [x] Phase 1 — Data pipeline and feature engineering
- [x] Phase 2 — ICC signal visualization
- [x] Phase 3 — Modular project structure
- [ ] Phase 4 — Backtesting engine
- [ ] Phase 5 — ML prediction model (Random Forest / LSTM)
- [ ] Phase 6 — Interactive dashboard

---

## Why This Project

This pipeline demonstrates a core skill in AI/ML engineering: **transforming raw, unstructured data into meaningful features**. Every predictive model trained on financial data depends on this kind of upstream engineering work. This project is the first stage of what can evolve into a full forecasting or trading signal system.

---

## Author

**Oluwanifemi Salami**  
IT Student @ University of Ghana | Aspiring AI/ML Engineer  
[LinkedIn](www.linkedin.com/in/oluwanifemi-salami-48945933b) · [GitHub](https://github.com/Nifemi29)