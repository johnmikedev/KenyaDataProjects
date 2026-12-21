"""Draw the README chart from outputs/02_by_county.csv.

    python chart.py

Needs: pip install pandas matplotlib (run run.py first).
"""
from pathlib import Path

import matplotlib.pyplot as plt
import pandas as pd

HERE = Path(__file__).parent
d = pd.read_csv(HERE / "outputs" / "02_by_county.csv").sort_values("pct_18_35", ascending=False)

YOUNG, OLD, INK, INK2 = "#257de0", "#f47230", "#191919", "#666666"
fig, ax = plt.subplots(figsize=(8, 11.5), dpi=150)
y = range(len(d))
ax.axvline(100, color=INK2, lw=1, ls=(0, (3, 3)), zorder=1)
ax.hlines(y, d.pct_18_35, d.pct_36_plus, color="#d0d0d0", lw=2, zorder=2)
ax.scatter(d.pct_18_35, y, s=42, color=YOUNG, edgecolor="white", linewidth=1.5, zorder=3, label="Aged 18 to 35")
ax.scatter(d.pct_36_plus, y, s=42, color=OLD, edgecolor="white", linewidth=1.5, zorder=3, label="Aged 36 and over")
ax.set_yticks(list(y), d.county, fontsize=8.5, color=INK)
ax.invert_yaxis()
ax.set_xlim(20, 135)
ax.set_xticks(range(20, 140, 20), [f"{v}%" for v in range(20, 140, 20)], fontsize=8.5, color=INK2)
ax.tick_params(length=0)
ax.grid(axis="x", color="#ececec", lw=0.8, zorder=0)
for s in ax.spines.values():
    s.set_visible(False)
ax.text(101.5, -1.2, "more voters than people", fontsize=8, color=INK2, va="bottom")
fig.text(0.02, 0.975, "Registered voters as a share of people that age, by county",
         fontsize=11.5, color=INK, fontweight="bold")
fig.text(0.02, 0.957, "IEBC register of 8 December 2026 against the 2019 census, aged to 2026 with deaths taken out",
         fontsize=8.5, color=INK2)
ax.legend(loc="lower right", frameon=False, fontsize=8.5)
fig.text(0.02, 0.012, "Data: IEBC, KNBS 2019 census, WHO life tables. Michael Macharia", fontsize=7.5, color=INK2)
fig.tight_layout(rect=(0, 0.02, 1, 0.945))
fig.savefig(HERE / "outputs" / "registered_by_age_and_county.png", facecolor="white")
print("wrote outputs/registered_by_age_and_county.png")
