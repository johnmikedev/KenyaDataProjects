# Kenya against its East African neighbours, 1990 to 2025

**[Interactive page](https://johnmikedev.github.io/kenya-data-projects/04-kenya-vs-east-africa/)** | **[Excel workbook](kenya-vs-east-africa.xlsx)**

Ten World Bank indicators for Kenya, Tanzania, Uganda, Rwanda and Ethiopia, plus the Sub-Saharan Africa average.

## What I found

- Kenya ranks **first of the five** on GDP per person ($2,363 in 2025, up from $415 in 2000), access to electricity (77%, up from 15%) and internet use (35%).
- It ranks **last on life expectancy** (63.8 years) and **fourth on youth unemployment** (15.2%, up from 6.8% in 2000).
- Under-5 deaths fell from 95 to 39 per 1,000 births since 2000. Tanzania and Rwanda are now slightly lower.

## The workbook

One sheet per indicator (years down, countries across, with a line chart), and a Scorecard sheet where every value is a formula: `INDEX`/`MATCH` to pull the year, `RANK` for Kenya's place, and `INDEX`/`MATCH` on `MAX` or `MIN` to name the leader. I checked the formulas by recalculating the workbook and comparing it with the Python output. They match.

## Files

- `data/world_bank_wdi.csv`: twelve indicators, six countries, 1990 to 2025, from the World Bank API
- `build.py`: builds the scorecard, the workbook and `dashboard.json`
- `outputs/`: the scorecard and one wide table per indicator
- `index.html`: the interactive page

Run it: `pip install pandas openpyxl`, then `python build.py`.

## Limits

Ranks use the latest year all five countries report. GDP is in current US dollars, so exchange rates move it. Youth unemployment is an ILO model estimate and doesn't capture underemployment.

## Data

World Bank, [World Development Indicators](https://databank.worldbank.org/source/world-development-indicators) (CC BY 4.0). Downloaded December 2026.
