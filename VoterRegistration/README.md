# Who's on Kenya's voter register, county by county

Interactive page: [johnmikedev.github.io/KenyaDataProjects/VoterRegistration](https://johnmikedev.github.io/KenyaDataProjects/VoterRegistration/)

![Registered voters as a share of people that age, by county](outputs/registered_by_age_and_county.png)

## Overview

IEBC released the voter register by county in December 2026, eight months before the August 2027 election. In this project I set it against the 2019 census to see what share of people in each county is registered, how that differs by age and sex, and whether new registrations since 2022 are keeping up with the people who turned 18.

## Data

- Register of voters as at 8 December 2026, from the annex of the [IEBC press release of 15 December 2026](https://www.iebc.or.ke/uploads/resources/5b068272ae82138e.pdf). It splits each county by age (18 to 35, 36 and over) and sex. I took the table out of the PDF with pdftotext and checked every row adds up.
- Each county's 2022 register, as the 2026 figure minus new voters since 2022, from [thenumbers.co.ke](https://thenumbers.co.ke/counties/).
- 2019 Kenya Population and Housing Census, Volume III, table 2.3 (people by county, sex and single year of age), from the [rKenyaCensus](https://github.com/Shelmith-Kariuki/rKenyaCensus) package.
- Probability of dying by age group for Kenya, 2019 to 2023, from the [WHO Global Health Observatory](https://www.who.int/data/gho/data/indicators/indicator-details/GHO/nqx---probability-of-dying-between-ages-x-and-x-n) life tables.

## Tools

- SQL (DuckDB)
- Python to run the queries, write the outputs and draw the chart (pandas, matplotlib)

## Method

The census was in August 2019 and the register is from December 2026, so I aged every 2019 cohort forward 7.3 years. Someone who was 11 in 2019 is 18 now. Then I took out the people who would have died since, using WHO's death rates for each age, separately for men and women. That removes about 2.1 million people from the 2019 count, most of them older.

People aged 18 to 35 now were about 11 to 28 in 2019. People who turned 18 after the 2022 register closed were about 11 to 15.

County names differ between the three files ("NAIROBI" in the census against "NAIROBI CITY" at IEBC, and IEBC writes Tharaka-Nithi with a spaced dash), so there's a lookup table that matches them.

## Findings

55.9% of people aged 18 to 35 are on the register. That leaves about 7.8 million young people who could vote but aren't registered.

Young women are further behind. 52.1% of women aged 18 to 35 are registered, against 59.8% of men. The gap is widest in Kisii (16 points) and Nyamira (15 points).

- Garissa has the lowest share of young people registered at 32.6%, then Turkana (34.3%), Mandera (35.9%) and Wajir (36.1%).
- Since the 2022 register, about 3.3 million new voters were added while about 6.1 million people came of age. That's roughly 54 new voters for every 100. Mandera is lowest at 18 per 100.
- For people 36 and over the register holds 108.2% of the population I estimate is alive. That's about 1.18 million more voters than people, and 40 of the 47 counties go over 100%. Siaya and Lamu are highest at 126.3%.

The last finding needs care. Going over 100% doesn't say why. People register where they grew up and live elsewhere, voters who died stay on the roll until they're removed, the census can miss people, and ages on ID cards don't always match the ages given to census takers. This data can't separate those. Even without taking out any deaths, 18 counties have more voters aged 36 and over than the census counted at that age. IEBC plans an independent audit of the register in February and March 2027.

## Limitations

Death rates are national, so every county gets the same rates. People who moved since 2019 are counted where they lived then, which matters most for young people moving to Nairobi. New voters are net: a county's register now minus its 2022 register, after transfers and removals. The register is IEBC's interim one and will change before the election.

## Files

- `data/iebc_county_age_sex_2026-12-08.csv` voters per county by age band and sex, from the IEBC annex
- `data/iebc_voters_by_county_2026-12-08.csv` registered voters per county, new voters since 2022, polling stations
- `data/knbs_v3_t2_3_county_single_age.csv` census population by county, sex and single year of age
- `data/who_kenya_life_table_nqx_2019_2023.csv` probability of dying by age group, men and women
- `data/county_name_key.csv` matches census and IEBC county names
- `sql/00_load.sql` loads the files, ages the census forward and takes out deaths
- `sql/01` to `sql/07` national totals, every county, the age gap, counties over 100%, women and men, new voters against people who came of age, and a check of the totals
- `run.py` runs every query and writes `outputs/*.csv` and `dashboard.json`
- `chart.py` draws the chart at the top of this README
- `index.html` the interactive page

## How to run

Install duckdb, pandas and matplotlib (`pip install duckdb pandas matplotlib`), then run `python run.py` and `python chart.py` from this folder.
