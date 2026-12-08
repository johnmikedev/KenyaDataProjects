# Maize prices across Kenya's markets, 2006 to 2020

Interactive page: [johnmikedev.github.io/KenyaDataProjects/MaizePrices](https://johnmikedev.github.io/KenyaDataProjects/MaizePrices/)

## Overview

Eldoret is in Kenya's maize belt, so I used it as the base. In this project I compared wholesale maize prices in Nairobi, Mombasa and Kisumu with Eldoret for the same months, and then looked at what four dryland towns pay for maize in the shops.

## Data

World Food Programme food prices for Kenya, from the [Humanitarian Data Exchange](https://data.humdata.org/dataset/wfp-food-prices-for-kenya) (CC BY-IGO). I downloaded it in December 2026 and kept only the maize rows.

## Tools

- SQL (DuckDB)
- Python to run the queries and write the outputs

## Findings

On average a 90 kg bag cost 26.3% more in Kisumu than in Eldoret in the same month. Nairobi was 14.6% more and Mombasa 9.5% more.

- Nairobi paid more than Eldoret in 90% of months.
- Every market hit its record price in 2017. The dearest bag was KES 5,200 in Kisumu in May 2017.
- In Lodwar, maize in the shops averaged 2.4 times the Eldoret wholesale price per kg. In Kitui it was 1.2 times.

## Limitations

The long wholesale series stops in early 2020. The dryland comparison sets a retail price against a wholesale one, so part of that gap is the shop's margin. Prices are not adjusted for inflation, but every gap compares the same month.

## Files

- `data/wfp_maize_prices_kenya.csv` maize rows from the WFP file
- `sql/00_load.sql` loads the data and sets up the two price series
- `sql/01` to `sql/05` yearly averages, the gap with Eldoret, price peaks, the dryland comparison and a check on how many months each market reports
- `run.py` runs every query and writes `outputs/*.csv` and `dashboard.json`
- `index.html` the interactive page

## How to run

Install duckdb and pandas (`pip install duckdb pandas`), then run `python run.py` from this folder.
