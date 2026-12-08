"""Kenya against its East African neighbours, 1990 to 2025, World Bank WDI.

    python build.py

Reads data/world_bank_wdi.csv. Writes:
  outputs/01_scorecard.csv          Kenya's latest value, change since 2000, rank among 5 countries
  outputs/02_wide_<indicator>.csv   one table per indicator, years down, countries across
  Kenya_vs_East_Africa.xlsx         the same tables plus a scorecard built from live formulas
  dashboard.json                    data for the interactive page
Needs: pip install pandas openpyxl
"""
import json
from pathlib import Path

import pandas as pd
from openpyxl import Workbook
from openpyxl.chart import LineChart, Reference
from openpyxl.styles import Alignment, Font, PatternFill
from openpyxl.utils import get_column_letter

HERE = Path(__file__).parent
OUT = HERE / "outputs"
OUT.mkdir(exist_ok=True)

COUNTRIES = {"KEN": "Kenya", "TZA": "Tanzania", "UGA": "Uganda", "RWA": "Rwanda", "ETH": "Ethiopia", "SSF": "Sub-Saharan Africa"}
PEERS = ["KEN", "TZA", "UGA", "RWA", "ETH"]  # ranked group; the regional average is shown, not ranked

# indicator -> (short name, unit, higher_is_better)
INDICATORS = {
    "NY.GDP.PCAP.CD":    ("GDP per person", "US$", True),
    "EG.ELC.ACCS.ZS":    ("Access to electricity", "% of people", True),
    "IT.NET.USER.ZS":    ("Internet use", "% of people", True),
    "IT.CEL.SETS.P2":    ("Mobile subscriptions", "per 100 people", True),
    "SP.URB.TOTL.IN.ZS": ("Living in towns and cities", "% of people", None),
    "NV.AGR.TOTL.ZS":    ("Agriculture share of GDP", "% of GDP", None),
    "SH.DYN.MORT":       ("Under-5 deaths", "per 1,000 births", False),
    "SP.DYN.LE00.IN":    ("Life expectancy", "years", True),
    "SL.UEM.1524.ZS":    ("Youth unemployment", "% of ages 15 to 24", False),
    "FP.CPI.TOTL.ZG":    ("Inflation", "% a year", False),
}

raw = pd.read_csv(HERE / "data" / "world_bank_wdi.csv")
raw = raw[raw.indicator.isin(INDICATORS) & raw.iso3.isin(COUNTRIES)]

wide = {}
for ind in INDICATORS:
    w = raw[raw.indicator == ind].pivot(index="year", columns="iso3", values="value")[list(COUNTRIES)]
    w = w.rename(columns=COUNTRIES).sort_index()
    wide[ind] = w
    w.round(2).to_csv(OUT / f"02_wide_{ind}.csv")

# Scorecard: latest year where all five peers have a value, so the rank is fair.
rows = []
for ind, (name, unit, better) in INDICATORS.items():
    w = wide[ind]
    peers = w[[COUNTRIES[c] for c in PEERS]].dropna()
    year = int(peers.index.max())
    latest = peers.loc[year]
    ke = latest["Kenya"]
    rank = None
    if better is not None:
        rank = int(latest.rank(ascending=not better, method="min")["Kenya"])
    ke_2000 = w.loc[2000, "Kenya"] if 2000 in w.index else None
    rows.append({
        "indicator": name, "unit": unit, "year": year,
        "kenya": round(float(ke), 3),
        "kenya_2000": None if pd.isna(ke_2000) else round(float(ke_2000), 3),
        "change_since_2000": None if pd.isna(ke_2000) else round(float(ke - ke_2000), 3),
        "region_avg": None if pd.isna(w.loc[year, "Sub-Saharan Africa"]) else round(float(w.loc[year, "Sub-Saharan Africa"]), 2),
        "rank_of_5": rank,
        "best_of_5": latest.idxmax() if better else (latest.idxmin() if better is False else None),
    })
score = pd.DataFrame(rows)
score.to_csv(OUT / "01_scorecard.csv", index=False)
print(score.to_string(index=False))

# ---- Excel workbook -------------------------------------------------------
wb = Workbook()
ws = wb.active
ws.title = "Scorecard"
head = Font(bold=True, color="FFFFFF")
fill = PatternFill("solid", fgColor="1F3A5F")
ws.append(["Kenya against its East African neighbours", None, None, None, None, None, None])
ws["A1"].font = Font(bold=True, size=14)
ws.append(["Source: World Bank, World Development Indicators (downloaded Dec 2026). Each sheet holds one indicator; this page reads from them with formulas."])
ws.append([])
cols = ["Indicator", "Unit", "Year", "Kenya", "Kenya in 2000", "Change since 2000", "Sub-Saharan Africa", "Kenya's rank of 5", "Best of 5"]
ws.append(cols)
for c in range(1, len(cols) + 1):
    ws.cell(row=4, column=c).font = head
    ws.cell(row=4, column=c).fill = fill
    ws.cell(row=4, column=c).alignment = Alignment(wrap_text=True)

sheet_names = {}
for i, (ind, (name, unit, better)) in enumerate(INDICATORS.items()):
    sn = name[:31]
    sheet_names[ind] = sn
    s = wb.create_sheet(sn)
    w = wide[ind]
    s.append(["Year"] + list(w.columns))
    for c in range(1, len(w.columns) + 2):
        s.cell(row=1, column=c).font = head
        s.cell(row=1, column=c).fill = fill
    for y, vals in w.iterrows():
        s.append([int(y)] + [None if pd.isna(v) else round(float(v), 4) for v in vals])
    s.column_dimensions["A"].width = 8
    for c in range(2, len(w.columns) + 2):
        s.column_dimensions[get_column_letter(c)].width = 14
    n = len(w) + 1
    ch = LineChart()
    ch.title = f"{name} ({unit})"
    ch.height, ch.width = 9, 20
    ch.add_data(Reference(s, min_col=2, max_col=len(w.columns) + 1, min_row=1, max_row=n), titles_from_data=True)
    ch.set_categories(Reference(s, min_col=1, min_row=2, max_row=n))
    s.add_chart(ch, "I2")

    r = 5 + i
    row = score.iloc[i]
    # Live formulas: look up the scorecard year in the indicator's sheet.
    q = f"'{sn}'"
    ws.cell(row=r, column=1, value=name)
    ws.cell(row=r, column=2, value=unit)
    ws.cell(row=r, column=3, value=int(row.year))
    ws.cell(row=r, column=4, value=f"=INDEX({q}!$B:$B,MATCH($C{r},{q}!$A:$A,0))")
    ws.cell(row=r, column=5, value=f"=INDEX({q}!$B:$B,MATCH(2000,{q}!$A:$A,0))")
    ws.cell(row=r, column=6, value=f'=IFERROR(D{r}-E{r},"")')
    ws.cell(row=r, column=7, value=f"=INDEX({q}!$G:$G,MATCH($C{r},{q}!$A:$A,0))")
    if better is not None:
        order = 0 if better else 1
        ws.cell(row=r, column=8, value=f"=RANK(D{r},INDEX({q}!$B:$F,MATCH($C{r},{q}!$A:$A,0),0),{order})")
        pick = "MAX" if better else "MIN"
        ws.cell(row=r, column=9, value=f"=INDEX({q}!$B$1:$F$1,MATCH({pick}(INDEX({q}!$B:$F,MATCH($C{r},{q}!$A:$A,0),0)),INDEX({q}!$B:$F,MATCH($C{r},{q}!$A:$A,0),0),0))")
    else:
        ws.cell(row=r, column=8, value="n/a")
        ws.cell(row=r, column=9, value="n/a")
    for c in (4, 5, 6, 7):
        ws.cell(row=r, column=c).number_format = "#,##0.0"

for c, wdt in zip("ABCDEFGHI", (28, 20, 8, 12, 14, 16, 18, 14, 14)):
    ws.column_dimensions[c].width = wdt
ws.cell(row=5 + len(INDICATORS) + 1, column=1,
        value="Rank and best-of-5 use the latest year all five countries report. n/a: no clear better direction (urban share, agriculture share).").font = Font(italic=True, color="666666")
wb.save(HERE / "Kenya_vs_East_Africa.xlsx")
print("\nwrote Kenya_vs_East_Africa.xlsx")

# ---- dashboard data -------------------------------------------------------
dash = {
    "countries": list(COUNTRIES.values()),
    "indicators": [
        {"id": ind, "name": n, "unit": u, "better": b,
         "years": [int(y) for y in wide[ind].index],
         "values": {c: [None if pd.isna(v) else round(float(v), 3) for v in wide[ind][c]] for c in wide[ind].columns}}
        for ind, (n, u, b) in INDICATORS.items()
    ],
    "scorecard": json.loads(score.to_json(orient="records")),
}
(HERE / "dashboard.json").write_text(json.dumps(dash, separators=(",", ":")))
print("wrote dashboard.json")
