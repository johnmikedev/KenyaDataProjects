"""Run every query in sql/ against the WFP data and save the results.

    python run.py

Writes outputs/*.csv (one per query) and dashboard.json (the data the
interactive page reads). Needs: pip install duckdb pandas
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
for q in sorted((HERE / "sql").glob("0[1-9]_*.sql")):
    df = con.execute(q.read_text()).df()
    df.to_csv(out / f"{q.stem}.csv", index=False)
    print(f"\n== {q.stem} ==\n{df.to_string(index=False)}")

# Data for the dashboard: monthly series, kept as plain numbers.
short = {
    "Eldoret town (Uasin Gishu)": "Eldoret",
    "Lodwar (Turkana)": "Lodwar",
}
def series(view):
    rows = con.execute(f"SELECT market, strftime(month, '%Y-%m') m, price_kes FROM {view} ORDER BY month").fetchall()
    data = {}
    for market, m, p in rows:
        data.setdefault(short.get(market, market), []).append([m, round(p, 2)])
    return data

dash = {
    "wholesale_bag": series("wholesale_bag"),
    "retail_kg": series("retail_kg"),
    "gap_vs_eldoret": con.execute((HERE / "sql" / "02_gap_vs_eldoret.sql").read_text()).df().replace(short).to_dict("records"),
    "arid": con.execute((HERE / "sql" / "04_arid_markets.sql").read_text()).df().replace(short).to_dict("records"),
    "spikes": con.execute((HERE / "sql" / "03_price_spikes.sql").read_text()).df().replace(short).assign(peak_month=lambda d: d.peak_month.astype(str).str[:7]).to_dict("records"),
}
(HERE / "dashboard.json").write_text(json.dumps(dash, separators=(",", ":")))
print("\nwrote dashboard.json")
