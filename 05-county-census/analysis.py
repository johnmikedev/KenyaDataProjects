"""Kenya's 47 counties in the 2019 census: people, towns, phones, internet, cooking fuel.

    python analysis.py

Reads the KNBS 2019 Census tables in data/ (Volumes II and IV, as published in
the rKenyaCensus package) and the county boundaries. Prints each finding,
writes outputs/*.csv, dashboard.json and counties.min.geojson (simplified
boundaries for the web map). Needs: pip install pandas shapely
"""
import json
import re
from pathlib import Path

import pandas as pd
from shapely.geometry import mapping, shape

HERE = Path(__file__).parent
DATA = HERE / "data"
OUT = HERE / "outputs"
OUT.mkdir(exist_ok=True)

ALIASES = {"NAIROBI CITY": "NAIROBI", "ELEGEYO MARAKWET": "ELGEYO MARAKWET"}  # census name / boundary-file spelling

def tidy(name):
    key = re.sub(r"[\s/\-]+", " ", name.strip().upper().replace("'", ""))
    return ALIASES.get(key, key)

pop = pd.read_csv(DATA / "knbs_v2_t2_2_population_area_density.csv")
urb = pd.read_csv(DATA / "knbs_v2_t2_2b_urban_population.csv")
phone = pd.read_csv(DATA / "knbs_v4_t2_32_mobile_phone_ownership.csv")
net = pd.read_csv(DATA / "knbs_v4_t2_33_internet_and_computer_use.csv")
fuel = pd.read_csv(DATA / "knbs_v4_t2_18_cooking_fuel.csv")

# National rows, used to check the county rows add up.
kenya_pop = pop.loc[pop.County == "KENYA", "Sex_Total"].iloc[0]
pop = pop[pop.County != "KENYA"].copy()
urb = urb[urb.County != "KENYA"].copy()
assert len(pop) == 47 and pop.Sex_Total.sum() == kenya_pop, "county populations don't add to the national total"

phone = phone[phone.AdminArea == "County"]
net = net[net.AdminArea == "County"]
fuel = fuel[fuel.AdminArea == "County"]
assert len(phone) == len(net) == len(fuel) == 47

c = pd.DataFrame({
    "key": pop.County.map(tidy),
    "county": pop.County.str.title(),
    "population": pop.Sex_Total.astype(int),
    "households": pop.Households_Total.astype(int),
    "area_km2": pop["LandArea(Sq km)"],
    "density_per_km2": pop["Density(Persons per Sq km)"],
})
c["household_size"] = (c.population / c.households).round(2)
c = c.merge(pd.DataFrame({"key": urb.County.map(tidy), "urban_pop": urb.Sex_Total}), on="key", how="left")
c["urban_pct"] = (100 * c.urban_pop.fillna(0) / c.population).round(1)
c = c.merge(pd.DataFrame({
    "key": phone.County.map(tidy),
    "phone_pct": phone.MPO_Total_Perc,
    "phone_men_pct": phone.MPO_Male_Perc,
    "phone_women_pct": phone.MPO_Female_Perc,
}), on="key")
c = c.merge(pd.DataFrame({
    "key": net.County.map(tidy),
    "internet_pct": net.UoI_Total_Perc,
    "internet_men_pct": net.UoI_Male_Perc,
    "internet_women_pct": net.UoI_Female_Perc,
}), on="key")
c = c.merge(pd.DataFrame({
    "key": fuel.County.map(tidy),
    "lpg_pct": fuel["Gas(LPG)"],
    "firewood_pct": fuel.Firewood,
    "charcoal_pct": fuel.Charcoal,
}), on="key")
assert len(c) == 47, "a county failed to match across tables"
c["internet_gender_gap_pts"] = (c.internet_men_pct - c.internet_women_pct).round(1)
c = c.sort_values("population", ascending=False)
c.drop(columns="key").to_csv(OUT / "01_county_table.csv", index=False)

print(f"Counties: {len(c)}. Population adds to the national total: {kenya_pop:,.0f}")

top5 = c.nlargest(5, "population")
share5 = top5.population.sum() / kenya_pop * 100
print(f"\nFive biggest counties hold {share5:.1f}% of Kenyans: " + ", ".join(top5.county))

print("\nDensity, people per km2: highest and lowest")
print(c.nlargest(3, "density_per_km2")[["county", "density_per_km2"]].to_string(index=False))
print(c.nsmallest(3, "density_per_km2")[["county", "density_per_km2"]].to_string(index=False))

print("\nInternet use (% of people aged 3 and over): highest and lowest")
print(c.nlargest(5, "internet_pct")[["county", "internet_pct"]].to_string(index=False))
print(c.nsmallest(5, "internet_pct")[["county", "internet_pct"]].to_string(index=False))
spread = c.internet_pct.max() / c.internet_pct.min()
print(f"Top county uses the internet {spread:.0f}x as much as the bottom one")

r_urban = c.internet_pct.corr(c.urban_pct)
r_lpg = c.internet_pct.corr(c.lpg_pct)
print(f"\nCorrelation across counties, internet use vs urban share: r = {r_urban:.2f}")
print(f"Correlation across counties, internet use vs cooking with LPG: r = {r_lpg:.2f}")

gap = c.sort_values("internet_gender_gap_pts", ascending=False)
print("\nWidest gaps between men and women online (percentage points):")
print(gap.head(5)[["county", "internet_men_pct", "internet_women_pct", "internet_gender_gap_pts"]].to_string(index=False))
print(f"Counties where women are online as much as or more than men: {(c.internet_gender_gap_pts <= 0).sum()}")

summary = pd.DataFrame([
    {"finding": "five_biggest_counties_share_pct", "value": round(share5, 1)},
    {"finding": "internet_top_to_bottom_ratio", "value": round(spread, 1)},
    {"finding": "corr_internet_urban", "value": round(r_urban, 2)},
    {"finding": "corr_internet_lpg", "value": round(r_lpg, 2)},
])
summary.to_csv(OUT / "02_headline_numbers.csv", index=False)

# Boundaries: simplify for the web, keep only the county key.
geo = json.loads((DATA / "kenya_counties.geojson").read_text())
feats = []
for f in geo["features"]:
    name = f["properties"].get("COUNTY_NAM")
    if not name:
        continue  # one empty feature in the source file
    g = shape(f["geometry"]).simplify(0.01, preserve_topology=True)
    feats.append({"type": "Feature", "properties": {"key": tidy(name)}, "geometry": mapping(g)})
keys = {f["properties"]["key"] for f in feats}
missing = set(c.key) - keys
assert not missing, f"no boundary for {missing}"

def rnd(obj):
    if isinstance(obj, float):
        return round(obj, 4)
    if isinstance(obj, (list, tuple)):
        return [rnd(x) for x in obj]
    return obj
for f in feats:
    f["geometry"]["coordinates"] = rnd(f["geometry"]["coordinates"])
(HERE / "counties.min.geojson").write_text(json.dumps({"type": "FeatureCollection", "features": feats}, separators=(",", ":")))

dash = {
    "kenya_population": int(kenya_pop),
    "counties": json.loads(c.to_json(orient="records")),
    "corr_internet_urban": round(r_urban, 2),
    "corr_internet_lpg": round(r_lpg, 2),
}
(HERE / "dashboard.json").write_text(json.dumps(dash, separators=(",", ":")))
print("\nwrote dashboard.json and counties.min.geojson")
