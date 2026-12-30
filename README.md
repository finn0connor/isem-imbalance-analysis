# I-SEM Imbalance Analysis (Original Master's Thesis Research Project Idea)

An analysis of the electricity imbalance price in Ireland's Integrated Single Electricity Market (I-SEM). It covers two questions: how the price is set, and when it spikes. It began as part of my master's thesis, which has since [moved to day-ahead and intraday prices](#why-this-work-stopped-here). The data is half-hourly, from February 2022 to September 2026.

The background, original objectives and literature review are in the [thesis interim report (PDF, November 2026)](foc_mai_thesis_imbalance_interim_report.pdf).

![Imbalance and day-ahead prices with spikes marked](figures/spike_week.png)

*Imbalance and day-ahead prices for the week of 5 January 2026, with spike periods marked.*

## Background

Generators and suppliers trade electricity ahead of time, but actual supply and demand never match those trades exactly. The system operators, EirGrid and SONI, balance the difference in real time by paying units to increase or decrease output. The imbalance price (PIMB) is set by the cost of those actions, and it is what participants pay or receive for being out of balance.

| Term | Meaning |
|---|---|
| PIMB | Imbalance settlement price (€/MWh), the average of six 5 minute prices |
| NIV | Net imbalance volume. Positive means the system is short, negative means it is long |
| Ranked set | The balancing actions accepted in a 5 minute period, in price order |
| PMEA | Price of the marginal energy action, which limits the prices used in the calculation |
| Spread | PIMB minus the day-ahead price for the same period |

## How the price is set

`src/pricing_mechanism.py` rebuilds SEMO's 5 minute pricing algorithm: flag the actions that cannot set the price, rank the rest, tag enough volume to cover the NIV, and take the volume-weighted average price of the most marginal 120 MW.

Tested on 1,701 periods from 1 to 6 January 2026, it matches the published price to within €0.01 in 96.5% of them. The largest difference is €0.08.

Rerunning the algorithm at different NIVs gives an imbalance curve: the price that would have been set had the system been that short or long.

![Imbalance curves for five periods](figures/imbalance_curves.png)

The price jumps as the system moves from long to short. In most of these periods it then climbs steeply beyond about 500 MW short. The curves only use actions that were accepted, so they are less reliable far from the actual NIV.

## When the price spikes

A spike is a period where the spread is above its 99th or below its 1st percentile over the previous 90 days. The 95th and 5th percentiles give a wider set of less extreme spikes.

- **Why the spread:** the imbalance price follows the day-ahead price, so high prices alone mostly pick out expensive days. The spread isolates what happened in balancing.
- **Why a rolling threshold:** volatility changes over time. A fixed threshold labels 0.08% of periods as upper spikes in 2023 and 2.49% in 2025. The rolling one stays between 0.77% and 1.47% in every year.

![Spread and spike rate against NIV](figures/spikes_vs_niv.png)

Main findings:

- **Spikes follow the direction of the imbalance.** Upper spikes almost never happen when the system is long. In the 5% of periods when it is shortest, 7.9% are upper spikes.
- **Gas affects volatility, not the level of the spread.** The spread itself is uncorrelated with the gas price (-0.04), but its monthly volatility rises with gas (rank correlation 0.68).
- **Most spikes are short.** Of 470 upper spike events, 281 last a single half hour. The longest lasts six and a half hours.
- **There is an unexplained ceiling.** From late 2024 the price repeatedly stops at around €490/MWh. This analysis does not identify the cause.

## Why this work stopped here

This analysis was the first stage of my master's thesis at Trinity College Dublin, which set out to forecast the imbalance price and find the drivers of its spikes using sensitivity analysis.

Looking further into the pricing mechanism changed that plan. The imbalance price depends on which actions the control room takes in real time. Those decisions involve operator judgement: two operators facing the same system conditions, such as falling inertia, may act at different points. That judgement is not recorded in market data, so a model cannot learn it and a sensitivity analysis cannot attribute price changes to it. On top of this, a lot of the balancing and constraint data is not actually made available to the public or even traders, which would make it even harder to attribute certain outputs to particular inputs.

With my supervisor's approval, and after discussing it with colleagues in the industry, I moved the thesis to day-ahead and intraday auction prices. These are driven more directly by fundamentals such as wind, demand and gas prices, which suits both machine learning and sensitivity analysis better.

## Notebooks

| Notebook | Contents |
|---|---|
| [`01_market_data`](notebooks/01_market_data.ipynb) | The imbalance price, NIV, 5 minute prices and backup price |
| [`02_imbalance_curves`](notebooks/02_imbalance_curves.ipynb) | Ranked sets, and price against NIV curves |
| [`03_pricing_validation`](notebooks/03_pricing_validation.ipynb) | The pricing algorithm checked against published prices |
| [`04_spike_definition`](notebooks/04_spike_definition.ipynb) | Choosing the spike definition, and when spikes occur |

The notebooks are saved with their outputs, so they can be read on GitHub without the data.

## Running it

The data is not included. The imbalance prices and ranked sets come from SEMO's market publications. The notebooks expect this folder structure:

    thesis-data/
      processed/master.parquet                              half-hourly prices, NIV, wind and gas
      individual_csvs/5_min/imbalance_pricing.csv           5 minute prices
      individual_csvs/5_min/ranked_sets/ranked_set_*.csv    ranked sets, one file per month

On Windows, `setup.bat` creates the environment, installs the packages and asks for the data folder:

    setup.bat
    .venv\Scripts\activate

Elsewhere, install `requirements.txt` and set the `THESIS_DATA` environment variable to the data folder.
