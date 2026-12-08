"""Kenya's electricity mix, 1990 to 2025, from Our World in Data.

    python analysis.py

Reads data/owid_electricity_selected.csv, prints each finding, writes
outputs/*.csv and dashboard.json. Needs: pip install pandas
"""
import json
from pathlib import Path

import pandas as pd

HERE = Path(__file__).parent
OUT = HERE / "outputs"
OUT.mkdir(exist_ok=True)

df = pd.read_csv(HERE / "data" / "owid_electricity_selected.csv")

# OWID's "other renewables excluding bioenergy" is, for Kenya, geothermal:
# Kenya has no tidal or wave power. Bioenergy is kept separate.
SOURCES = {
    "other_renewable_exc_biofuel_electricity": "Geothermal",
    "hydro_electricity": "Hydro",
    "wind_electricity": "Wind",
    "solar_electricity": "Solar",
    "biofuel_electricity": "Bioenergy",
    "oil_electricity": "Oil",
}

ke = df[df.country == "Kenya"].set_index("year").sort_index()
ke = ke[ke.electricity_generation.notna()]

# 1. Generation by source, TWh.
mix = ke[list(SOURCES)].rename(columns=SOURCES).fillna(0)
mix["Total"] = ke.electricity_generation
mix.round(3).to_csv(OUT / "01_generation_by_source_twh.csv")

# 2. Shares of the total, %.
share = mix[list(SOURCES.values())].div(mix.Total, axis=0).mul(100)
share.round(1).to_csv(OUT / "02_share_by_source_pct.csv")

first, last = int(mix.index.min()), int(mix.index.max())
print(f"Years covered: {first} to {last}")
print(f"\nTotal generation: {mix.Total[first]:.2f} TWh in {first}, {mix.Total[last]:.2f} TWh in {last} "
      f"({mix.Total[last] / mix.Total[first]:.1f}x)")
print(f"\nShares in {last}:")
print(share.loc[last].sort_values(ascending=False).round(1).to_string())

# 3. When geothermal overtook hydro.
overtake = share[share.Geothermal > share.Hydro].index
first_overtake = int(overtake.min()) if len(overtake) else None
print(f"\nFirst year geothermal produced more than hydro: {first_overtake}")

# 4. Hydro in dry years: change in hydro output against the year before.
hydro = mix.Hydro
hydro_change = (hydro.pct_change() * 100).round(1)
dips = hydro_change[hydro_change < -10].sort_values()
pd.DataFrame({"hydro_twh": hydro.round(2), "change_vs_prior_year_pct": hydro_change}).to_csv(OUT / "03_hydro_year_on_year.csv")
print("\nYears hydro output fell by more than 10%:")
print(dips.to_string())

# 5. Fossil share by year: how much oil the grid still burns.
fossil = share.Oil
print(f"\nOil share: peak {fossil.max():.1f}% in {int(fossil.idxmax())}, {fossil[last]:.1f}% in {last}")

# 6. Kenya against its neighbours and peers, latest year each country has.
peers = (
    df[df.low_carbon_share_elec.notna() & df.electricity_generation.notna()]
    .sort_values("year")
    .groupby("country")
    .tail(1)[["country", "year", "low_carbon_share_elec", "per_capita_electricity", "electricity_generation"]]
    .sort_values("low_carbon_share_elec", ascending=False)
)
peers.round(1).to_csv(OUT / "04_peers_latest_year.csv", index=False)
print("\nLow-carbon share of electricity, latest year:")
print(peers.round(1).to_string(index=False))

dash = {
    "years": [int(y) for y in mix.index],
    "sources": list(SOURCES.values()),
    "twh": {s: [round(v, 3) for v in mix[s]] for s in SOURCES.values()},
    "total": [round(v, 2) for v in mix.Total],
    "hydro_change": [None if pd.isna(v) else float(v) for v in hydro_change],
    "first_geo_over_hydro": first_overtake,
    "peers": peers.round(1).to_dict("records"),
}
(HERE / "dashboard.json").write_text(json.dumps(dash, separators=(",", ":")))
print("\nwrote dashboard.json")
