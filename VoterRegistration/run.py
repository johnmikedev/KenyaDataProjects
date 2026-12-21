"""Run every query in sql/ and save the results.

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
results = {}
for q in sorted((HERE / "sql").glob("0[1-9]_*.sql")):
    df = con.execute(q.read_text()).df()
    df.to_csv(out / f"{q.stem}.csv", index=False)
    results[q.stem] = df
    print(f"\n== {q.stem} ==\n{df.to_string(index=False)}")

def records(df):
    return json.loads(df.to_json(orient="records"))

dash = {
    "national": records(results["01_national"])[0],
    "counties": records(results["02_by_county"]),
    "youth_gap": records(results["03_youth_gap"]),
    "over_100": records(results["04_over_100"]),
    "women_men": records(results["05_women_men"]),
    "keeping_up": records(results["06_keeping_up"]),
}
(HERE / "dashboard.json").write_text(json.dumps(dash, separators=(",", ":")))
print("\nwrote dashboard.json")
