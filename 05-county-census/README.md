# Kenya's 47 counties in the 2019 census

**[Interactive map](https://johnmikedev.github.io/kenya-data-projects/05-county-census/)**

Population, towns, mobile phones, internet use and cooking fuel for every county, joined from five census tables and mapped.

## What I found

- The five biggest counties (Nairobi, Kiambu, Nakuru, Kakamega, Bungoma) hold **26.3%** of Kenya's 47.6 million people.
- **52.4% of people in Nairobi** used the internet, against **6.9% in Turkana**. Mandera, West Pokot, Marsabit and Wajir are all under 9%.
- Across counties, internet use tracks the share of people in towns (r = 0.78) and cooking with LPG even more closely (r = 0.95). That shows they rise together, not that one causes the other.
- Men are more likely to be online than women in every county. The widest gaps are in Lamu, Bomet and Kericho, about 8 percentage points.

## The data problem I found

My first source was a county table on Wikipedia. Its county populations added up to 48,142,296, which is 578,000 more than the census total of 47,564,296 printed at the bottom of the same table. All of the difference was in Turkana, listed at 1,504,976 instead of 926,976. I switched to the census tables themselves, and the script now refuses to run unless the counties add up to the national total.

## Files

- `data/knbs_*.csv`: five tables from the KNBS 2019 census reports (Volumes II and IV)
- `data/kenya_counties.geojson`: county boundaries
- `analysis.py`: joins the tables, checks the totals, works out the findings; writes `outputs/*.csv`, `dashboard.json` and a simplified `counties.min.geojson`
- `index.html`: the interactive map

Run it: `pip install pandas shapely`, then `python analysis.py`.

## Data

Kenya National Bureau of Statistics, 2019 Kenya Population and Housing Census, Volumes II and IV, as published in [rKenyaCensus](https://github.com/Shelmith-Kariuki/rKenyaCensus). County boundaries from [kenya-election-data](https://github.com/mikelmaron/kenya-election-data).
