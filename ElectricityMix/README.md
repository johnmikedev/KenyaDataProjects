# Kenya's electricity mix, 2000 to 2025

Interactive page: [johnmikedev.github.io/KenyaDataProjects/ElectricityMix](https://johnmikedev.github.io/KenyaDataProjects/ElectricityMix/)

## Overview

I wanted to see where Kenya's electricity comes from each year, how much of it is geothermal now compared with twenty years ago, and how that compares with other countries in the region.

## Data

The [Our World in Data energy dataset](https://github.com/owid/energy-data) (CC BY 4.0), which is built from the Energy Institute Statistical Review of World Energy and Ember.

## Tools

- Python (pandas)

## Findings

Kenya generated 14.0 TWh in 2025. That is 3.3 times the 4.3 TWh it made in 2000.

- Geothermal made 45.9% of it. Then hydro 20.9%, wind 16.4%, oil 10.0%, solar 4.6% and bioenergy 2.1%.
- 2015 was the first year geothermal produced more than hydro.
- Oil went from 59.6% of generation in 2000 down to 10.0% in 2025.
- In nine of the years, hydro output fell by more than 10% on the year before. The worst was 2009, down 23.8%.
- 90% of Kenya's power is low-carbon. Of the countries I compared, only Ethiopia (100%) and Uganda (97%) are higher.

## Limitations

OWID has an "other renewables" column that includes tidal and wave power. Kenya has neither, so I counted it as geothermal. These are generation numbers, not consumption, so imports and line losses are not included.

## Files

- `data/owid_electricity_selected.csv` the countries and columns I used from the OWID dataset
- `analysis.py` every step, printed as it runs, and writes `outputs/*.csv` and `dashboard.json`
- `index.html` the interactive page

## How to run

`pip install pandas`, then `python analysis.py`.
