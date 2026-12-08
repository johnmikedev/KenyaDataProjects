# Kenya against its East African neighbours, 1990 to 2025

Interactive page: [johnmikedev.github.io/KenyaDataProjects/KenyaVsEastAfrica](https://johnmikedev.github.io/KenyaDataProjects/KenyaVsEastAfrica/)
Excel workbook: [KenyaVsEastAfrica.xlsx](KenyaVsEastAfrica.xlsx)

## Overview

This project compares Kenya with Tanzania, Uganda, Rwanda and Ethiopia, plus the Sub-Saharan Africa average, on ten World Bank indicators. There is an Excel workbook and an interactive page, both built from the same numbers.

## Data

World Bank [World Development Indicators](https://databank.worldbank.org/source/world-development-indicators) (CC BY 4.0), downloaded in December 2026 through the World Bank API.

## Tools

- Excel (INDEX/MATCH, RANK, line charts)
- Python (pandas, openpyxl) to build the workbook

## Findings

Kenya ranks first of the five on GDP per person ($2,363 in 2025, up from $415 in 2000), access to electricity (77%, up from 15%) and internet use (35%).

It does worse on health and jobs. Kenya is last on life expectancy (63.8 years) and fourth on youth unemployment, which went from 6.8% in 2000 to 15.2%.

Under-5 deaths dropped from 95 to 39 per 1,000 births since 2000. Tanzania and Rwanda are now slightly lower though.

## The workbook

There is one sheet per indicator, with years going down, countries across and a line chart. The Scorecard sheet is all formulas: INDEX/MATCH pulls the year, RANK gives Kenya's place, and INDEX/MATCH on MAX or MIN names the leader. To check the formulas I recalculated the workbook and compared it with the Python output, and they match.

## Limitations

Ranks use the latest year that all five countries report. GDP is in current US dollars, so exchange rates move it around. Youth unemployment is an ILO model estimate and it doesn't show underemployment.

## Files

- `data/world_bank_wdi.csv` twelve indicators, six countries, 1990 to 2025
- `build.py` builds the scorecard, the workbook and `dashboard.json`
- `outputs/` the scorecard and one table per indicator
- `index.html` the interactive page

## How to run

`pip install pandas openpyxl`, then `python build.py`.
