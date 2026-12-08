# 45 years of Nairobi rain, 1981 to 2025

**[Interactive page](https://johnmikedev.github.io/kenya-data-projects/02-nairobi-rainfall/)**

Daily rain and temperature for central Nairobi, split into the long rains (March to May) and the short rains (October to December).

## What I found

- The **2019 short rains brought 1,218 mm**, against a median season of 179 mm. That's 6.8 times normal and the wettest season of either kind in the record.
- The driest long rains were 2000 (93 mm), 1993 and 2009. The driest short rains were 1998 (68 mm), 2007 and 1987.
- 2011 to 2020 was the wettest decade, averaging 888 mm a year and 5.8 days a year with 20 mm or more.
- The average daytime high rose about **0.4 °C a decade** (R² 0.57). Night-time lows show no clear trend.

## Files

- `data/nairobi_daily_1981_2025.csv`: daily rain, high and low, from the Open-Meteo historical API
- `sql/00_load.sql`: loads the data and tags each day with its season
- `sql/01` to `sql/06`: rain by year and season, wettest and driest seasons, decades, temperature trend, wettest days, completeness check
- `run.py`: runs every query, writes `outputs/*.csv` and `dashboard.json`
- `index.html`: the interactive page

Run it: `pip install duckdb pandas`, then `python run.py`.

## Limits

ERA5 is a reanalysis on a grid about 25 km wide, not a rain gauge. It's good for trends and comparisons over time, less so for the exact total at one spot. Seasons are fixed calendar months.

## Data

[Open-Meteo](https://open-meteo.com/en/docs/historical-weather-api) historical weather API (CC BY 4.0), ERA5 reanalysis from ECMWF / Copernicus. Pulled for latitude -1.2864, longitude 36.8172.
