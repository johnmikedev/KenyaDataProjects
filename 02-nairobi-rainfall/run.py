"""Run every query in sql/ against the Nairobi daily weather and save results.

    python run.py

Writes outputs/*.csv and dashboard.json. Needs: pip install duckdb pandas
"""
import json
from pathlib import Path

import duckdb

HERE = Path(__file__).parent
con = duckdb.connect()
con.execute(f"SET file_search_path = '{HERE.as_posix()}'")
con.execute((HERE / "sql" / "00_load.sql").read_text())

out = HERE / "outputs"
out.mkdir(exist_ok=True)
results = {}
for q in sorted((HERE / "sql").glob("0[1-9]_*.sql")):
    df = con.execute(q.read_text()).df()
    df.to_csv(out / f"{q.stem}.csv", index=False)
    results[q.stem] = df
    print(f"\n== {q.stem} ==\n{df.to_string(index=False)}")

seasons = results["01_rain_by_year_season"]
years = sorted(seasons.year.unique().tolist())
def col(season, field):
    s = seasons[seasons.season == season].set_index("year")[field]
    return [float(s.get(y, 0)) for y in years]

# Cumulative rain through each year, one point per day, for the year picker.
daily = con.execute("SELECT year, day, rain_mm FROM daily_season ORDER BY day").df()
cum = {}
for y, g in daily.groupby("year"):
    cum[int(y)] = [round(v, 1) for v in g.rain_mm.cumsum().tolist()]

temps = con.execute("SELECT year, ROUND(AVG(tmax_c),2) tmax, ROUND(AVG(tmin_c),2) tmin FROM daily_season GROUP BY year ORDER BY year").df()

dash = {
    "years": [int(y) for y in years],
    "long_rains": col("Long rains (Mar to May)", "rain_mm"),
    "short_rains": col("Short rains (Oct to Dec)", "rain_mm"),
    "rest": col("Rest of year", "rain_mm"),
    "cumulative": cum,
    "tmax": temps.tmax.tolist(),
    "tmin": temps.tmin.tolist(),
    "decades": results["03_by_decade"].to_dict("records"),
    "trend": results["04_temperature_trend"].to_dict("records")[0],
    "wettest_days": results["05_wettest_days"].assign(day=lambda d: d.day.astype(str)).to_dict("records"),
}
(HERE / "dashboard.json").write_text(json.dumps(dash, separators=(",", ":")))
print("\nwrote dashboard.json")
