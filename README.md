# Data projects on Kenya

Five analysis projects on public Kenyan data. Each one has the raw data, the code that produces every number, and an interactive page with the charts.

**Live pages: [johnmikedev.github.io/kenya-data-projects](https://johnmikedev.github.io/kenya-data-projects/)**

| Project | What I found | Tools | Data |
| --- | --- | --- | --- |
| [Maize prices](01-maize-prices) | Kisumu paid 26% more than Eldoret for the same bag of maize, month for month | SQL (DuckDB) | World Food Programme, 2006 to 2020 |
| [Nairobi rainfall](02-nairobi-rainfall) | The 2019 short rains were almost seven times a normal season | SQL (DuckDB) | Open-Meteo / ERA5, 1981 to 2025 |
| [Electricity mix](03-electricity-mix) | Geothermal overtook hydro in 2015 and now makes 46% of Kenya's power | Python, pandas | Our World in Data, 2000 to 2025 |
| [Kenya vs East Africa](04-kenya-vs-east-africa) | Kenya leads its neighbours on income and power, and trails on youth jobs and life expectancy | Excel, Python | World Bank WDI, 1990 to 2025 |
| [County census](05-county-census) | 52% of people in Nairobi use the internet, against 7% in Turkana | Python, pandas, D3 | KNBS 2019 census |

Every page has a hover tooltip on each chart, a table view of the numbers, and works on a phone. Add `?embed` to a page's address to get just the main chart, for embedding in another site.

## Run any project

Each folder has a `run.py`, `analysis.py` or `build.py`. Install what its header says (`duckdb`, `pandas`, `openpyxl` or `shapely`) and run it from inside the folder. It rewrites `outputs/` and the `dashboard.json` the page reads.

To view the pages locally: `python -m http.server` in this folder, then open http://localhost:8000.

## Licence

Code is MIT licensed. Each dataset keeps its own licence, listed in that project's README.

Michael Macharia, Nairobi. [LinkedIn](https://www.linkedin.com/in/michael-macharia-82a731415/) | [Datafolio](https://datafolio.online)
