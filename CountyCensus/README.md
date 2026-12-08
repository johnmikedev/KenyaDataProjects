# Kenya's 47 counties in the 2019 census

Interactive map: [johnmikedev.github.io/KenyaDataProjects/CountyCensus](https://johnmikedev.github.io/KenyaDataProjects/CountyCensus/)

## Overview

In this project I joined five tables from the 2019 census to compare every county on population, how many people live in towns, mobile phones, internet use and cooking fuel. Then I put it on a map.

## Data

Kenya National Bureau of Statistics, 2019 Kenya Population and Housing Census, Volumes II and IV, as published in the [rKenyaCensus](https://github.com/Shelmith-Kariuki/rKenyaCensus) package. County boundaries are from [kenya-election-data](https://github.com/mikelmaron/kenya-election-data).

## Tools

- Python (pandas, shapely)
- D3 for the map

## A problem with my first source

I started with a county table on Wikipedia. Its county populations added up to 48,142,296, which is 578,000 more than the census total of 47,564,296 printed at the bottom of the same table. All of the difference was Turkana, which was listed as 1,504,976 instead of 926,976.

So I switched to the census tables. The script now stops if the counties don't add up to the national total.

## Findings

The five biggest counties (Nairobi, Kiambu, Nakuru, Kakamega and Bungoma) have 26.3% of Kenya's 47.6 million people.

- 52.4% of people in Nairobi used the internet, against 6.9% in Turkana. Mandera, West Pokot, Marsabit and Wajir are all under 9%.
- Across counties, internet use goes up with the share of people living in towns (r = 0.78) and even more with cooking on LPG (r = 0.95). This only shows they rise together, not that one causes the other.
- In every county men are more likely to be online than women. The biggest gaps are in Lamu, Bomet and Kericho, at about 8 percentage points.

## Files

- `data/knbs_*.csv` five tables from the census reports
- `data/kenya_counties.geojson` county boundaries
- `analysis.py` joins the tables, checks the totals and works out the findings. It writes `outputs/*.csv`, `dashboard.json` and a smaller `counties.min.geojson`
- `index.html` the interactive map

## How to run

`pip install pandas shapely`, then `python analysis.py`.
