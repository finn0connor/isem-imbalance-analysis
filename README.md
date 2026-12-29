# isem-imbalance-analysis

An analysis of the Irish electricity imbalance price (PIMB) in the I-SEM: how it is set, when it spikes, and how well simple forecasts predict it. The data runs from February 2022 to September 2026.

## Main results

- **Pricing algorithm.** A Python version of SEMO's 5 minute imbalance pricing algorithm matches the published price to within €0.01 in 96.5% of periods, and the marginal energy action price in all of them (1,701 periods, 1-6 January 2026).
- **Spike definition.** A spike is a period where the PIMB minus day-ahead spread is beyond a rolling 90-day percentile. Monthly spread volatility rises with the gas price (rank correlation 0.68).
- **Naive forecasts.** The latest auction price is the best naive forecast at every decision point, with a mean absolute error of €59 to €70/MWh. On upper spikes (above the 99th percentile) the error is €218 to €254/MWh.

## Notebooks

| Notebook | What it does |
|---|---|
| `01_market_data` | Settlement price, net imbalance volume (NIV), 5 minute prices and the backup price |
| `02_imbalance_curves` | Ranked sets of balancing actions, and price against NIV curves |
| `03_pricing_validation` | Checks the pricing algorithm against SEMO's published prices |
| `04_spike_definition` | Compares fixed and rolling spike definitions |
| `05_baselines` | Naive forecasts at the day-ahead and intraday decision points |

## Layout

    config/
      paths.py              where the data is
      decision_points.py    decision time before each auction
    src/
      imbalance_data.py     loads the prices and ranked sets
      pricing_mechanism.py  the 5 minute pricing algorithm
      spikes.py             spike labels
      naive.py              naive forecasts
      evaluation.py         error metrics
    notebooks/

## Data

The data is not included. The notebooks read these files from the folder set in the `THESIS_DATA` environment variable:

    processed/master.parquet                            half-hourly prices, NIV, wind and gas
    individual_csvs/5_min/imbalance_pricing.csv         5 minute prices
    individual_csvs/5_min/ranked_sets/ranked_set_*.csv  one file per month

The imbalance prices and ranked sets come from SEMO's market publications.

## Setup (Windows)

    setup.bat
    .venv\Scripts\activate
