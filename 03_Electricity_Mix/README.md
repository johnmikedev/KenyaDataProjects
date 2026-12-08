# Kenya's electricity mix, 2000 to 2025

**[Interactive page](https://johnmikedev.github.io/Kenya_Data_Projects/03_Electricity_Mix/)**

Where Kenya's power comes from, year by year, and how that compares with other countries.

## What I found

- Kenya generated **14.0 TWh in 2025**, 3.3 times the 4.3 TWh of 2000.
- **Geothermal made 45.9%** of it, then hydro 20.9%, wind 16.4%, oil 10.0%, solar 4.6% and bioenergy 2.1%.
- Geothermal first produced more than hydro in **2015**.
- Oil fell from 59.6% of generation in 2000 to 10.0% in 2025.
- Hydro output fell by more than 10% on the year before in nine years, worst in 2009 (down 23.8%).
- Kenya's grid is 90% low-carbon, behind only Ethiopia (100%) and Uganda (97%) of the countries compared.

## Files

- `data/owid_electricity_selected.csv`: the countries and columns used, from OWID's energy dataset
- `analysis.py`: every step, printed as it runs; writes `outputs/*.csv` and `dashboard.json`
- `index.html`: the interactive page

Run it: `pip install pandas`, then `python analysis.py`.

## Limits

OWID's "other renewables" column includes tidal and wave power. Kenya has neither, so I treat it as geothermal. These are generation figures, not consumption, so imports and line losses aren't counted.

## Data

[Our World in Data energy dataset](https://github.com/owid/energy-data) (CC BY 4.0), built from the Energy Institute Statistical Review of World Energy and Ember.
