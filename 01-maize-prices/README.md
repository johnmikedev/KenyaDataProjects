# Maize prices across Kenya's markets, 2006 to 2020

**[Interactive page](https://johnmikedev.github.io/kenya-data-projects/01-maize-prices/)**

Eldoret is in Kenya's maize belt. I compared wholesale maize prices in Nairobi, Mombasa and Kisumu with Eldoret month by month, and looked at what four dryland towns pay at the shop.

## What I found

- A 90 kg bag cost **26.3% more in Kisumu** than in Eldoret on average, 14.6% more in Nairobi and 9.5% more in Mombasa, comparing the same months.
- Nairobi paid more than Eldoret in **90% of months**.
- Every market hit its record in 2017. The dearest bag was **KES 5,200 in Kisumu in May 2017**.
- In Lodwar, retail maize averaged **2.4 times** the Eldoret wholesale price per kg. In Kitui it was 1.2 times.

## Files

- `data/wfp_maize_prices_kenya.csv`: maize rows from WFP's Kenya food price file
- `sql/00_load.sql`: loads the data and defines the two series used
- `sql/01` to `sql/05`: yearly averages, the gap against Eldoret, price peaks, the dryland comparison and a coverage check
- `run.py`: runs every query, writes `outputs/*.csv` and `dashboard.json`
- `index.html`: the interactive page

Run it: `pip install duckdb pandas`, then `python run.py`.

## Limits

The long wholesale series ends in early 2020. The dryland comparison sets a retail price against a wholesale one, so part of the gap is the shop's margin. Prices are nominal, but every gap compares the same month.

## Data

World Food Programme, Kenya food prices, from the [Humanitarian Data Exchange](https://data.humdata.org/dataset/wfp-food-prices-for-kenya) (CC BY-IGO). Downloaded December 2026.
