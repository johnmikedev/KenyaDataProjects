# Kenya Data Projects

This repo has six analysis projects I did on public data about Kenya. Each folder has the raw data, the code that produces every number and an interactive page with the charts.

Live pages: [johnmikedev.github.io/KenyaDataProjects](https://johnmikedev.github.io/KenyaDataProjects/)

## Projects

| Project | What I found | Tools | Data |
| --- | --- | --- | --- |
| [Voter register](VoterRegistration) | Only 56% of 18 to 35 year olds are registered, while the register has 108 voters aged 36 and over for every 100 people that age | SQL (DuckDB) | IEBC register December 2026, KNBS 2019 census, WHO life tables |
| [Maize prices](MaizePrices) | Kisumu paid 26% more than Eldoret for the same bag of maize, month for month | SQL (DuckDB) | World Food Programme, 2006 to 2020 |
| [Nairobi rainfall](NairobiRainfall) | The 2019 short rains were almost seven times a normal season | SQL (DuckDB) | Open-Meteo / ERA5, 1981 to 2025 |
| [Electricity mix](ElectricityMix) | Geothermal overtook hydro in 2015 and now makes 46% of Kenya's power | Python, pandas | Our World in Data, 2000 to 2025 |
| [Kenya vs East Africa](KenyaVsEastAfrica) | Kenya leads its neighbours on income and power, but trails on youth jobs and life expectancy | Excel, Python | World Bank WDI, 1990 to 2025 |
| [County census](CountyCensus) | 52% of people in Nairobi use the internet, against 7% in Turkana | Python, pandas, D3 | KNBS 2019 census |

The charts have hover tooltips and a table view, and the pages work on a phone. If you add `?embed` to the end of a page's address you get just the main chart, which is handy for putting it inside another site.

## How to run a project

Each folder has a `run.py`, `analysis.py` or `build.py`. Install what it lists at the top (duckdb, pandas, openpyxl or shapely) and run it from inside that folder. It rewrites `outputs/` and the `dashboard.json` file the page reads.

To look at the pages on your own computer, run `python -m http.server` in this folder and open http://localhost:8000.

## License

The code is MIT licensed. Each dataset keeps its own licence, which is listed in that project's README.

Michael Macharia, Nairobi. [LinkedIn](https://www.linkedin.com/in/michaelmachariadata/) | [Datafolio](https://datafolio.online)
