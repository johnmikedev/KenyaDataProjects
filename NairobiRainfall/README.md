# 45 years of Nairobi rain, 1981 to 2025

Interactive page: [johnmikedev.github.io/KenyaDataProjects/NairobiRainfall](https://johnmikedev.github.io/KenyaDataProjects/NairobiRainfall/)

## Overview

This project looks at daily rain and temperature for central Nairobi from 1981 to 2025. I split each year into the long rains (March to May) and the short rains (October to December) to see how the seasons have changed.

## Data

Daily rain, high and low temperature from the [Open-Meteo](https://open-meteo.com/en/docs/historical-weather-api) historical weather API (CC BY 4.0). It comes from the ERA5 reanalysis by ECMWF / Copernicus. I pulled it for latitude -1.2864, longitude 36.8172.

## Tools

- SQL (DuckDB)
- Python to run the queries

## Findings

The 2019 short rains were the big outlier. They brought 1,218 mm against a median season of 179 mm, which is 6.8 times normal and the wettest season of either kind in the whole record.

- The driest long rains were 2000 (93 mm), 1993 and 2009. The driest short rains were 1998 (68 mm), 2007 and 1987.
- 2011 to 2020 was the wettest decade. It averaged 888 mm a year and 5.8 days a year with 20 mm or more.
- The average daytime high went up by about 0.4 °C a decade (R² 0.57). Night-time lows have no clear trend.

## Limitations

ERA5 is not a rain gauge. It is a model on a grid about 25 km wide, so it is good for trends over time but less exact for one spot. The seasons are fixed calendar months, even though the rains don't always start on time.

## Files

- `data/nairobi_daily_1981_2025.csv` daily rain, high and low from Open-Meteo
- `sql/00_load.sql` loads the data and tags each day with its season
- `sql/01` to `sql/06` rain by year and season, wettest and driest seasons, decades, temperature trend, wettest days and a completeness check
- `run.py` runs every query and writes `outputs/*.csv` and `dashboard.json`
- `index.html` the interactive page

## How to run

`pip install duckdb pandas`, then `python run.py` from this folder.
