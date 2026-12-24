"""q2_projections.py - Question 2: projections change what a map says.

2.1 each continent's share of total map area in Web Mercator and Equal Earth;
2.2 the Question 1 map in Web Mercator beside the Equal Earth version.
Run from the repository root:  python code/q2_projections.py
"""

import sys
import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
sys.path.insert(0, "code")
from common import (world, solar, clean, save, class_legend, classify,
                    KEY, EQUAL_EARTH, WEB_MERCATOR, NO_DATA, SOURCE)

W = world()
W = W[W["CONTINENT"] != "Antarctica"]           # all map units except Antarctica

# ---- 2.1 Continent shares of total area -------------------------------------------
# Area is measured on the projected (flat) map, in square metres, so it shows
# how much of the page each continent covers in that projection.
rows = {}
for name, crs in [("Web Mercator (EPSG:3857)", WEB_MERCATOR), ("Equal Earth (EPSG:8857)", EQUAL_EARTH)]:
    a = W.to_crs(crs).area
    rows[name] = 100 * a.groupby(W["CONTINENT"]).sum() / a.sum()
T = pd.DataFrame(rows).sort_values("Equal Earth (EPSG:8857)", ascending=False).round(1)
T["Mercator / Equal Earth"] = (T.iloc[:, 0] / T.iloc[:, 1]).round(2)
# Note: Natural Earth puts all of Russia in CONTINENT = "Europe".
europe_russia = W.loc[W["CONTINENT"] == "Europe", "ADMIN"].eq("Russia").any()
T.to_csv("figures/q2_continent_area_shares.csv")

# ---- 2.2 The Question 1 map in both projections -------------------------------------
d23 = clean(solar(), 2023)
M = W.merge(d23[["iso_code", "solar_share_elec"]], how="left", left_on=KEY, right_on="iso_code")
BINS = [0, 1, 3, 6, 10, 20, 100]
LABELS = ["under 1", "1 to 3", "3 to 6", "6 to 10", "10 to 20", "20 or more"]
COLORS = plt.get_cmap("YlOrRd")(np.linspace(0.12, 0.95, len(LABELS)))
has = M["solar_share_elec"].notna()
M["cls"] = -1
M.loc[has, "cls"] = classify(M.loc[has, "solar_share_elec"], BINS)

fig, axes = plt.subplots(1, 2, figsize=(14, 6.2))
for ax, (title, crs) in zip(axes, [("Web Mercator (EPSG:3857)", WEB_MERCATOR),
                                   ("Equal Earth (EPSG:8857)", EQUAL_EARTH)]):
    P = M.to_crs(crs)
    P[P["cls"] == -1].plot(ax=ax, color=NO_DATA, edgecolor="white", linewidth=0.25)
    for i, c in enumerate(COLORS):
        P[P["cls"] == i].plot(ax=ax, color=c, edgecolor="white", linewidth=0.25)
    ax.set_axis_off()
    af, eu = T.loc["Africa"].iloc[[0, 1]], T.loc["Europe"].iloc[[0, 1]]
    share = af.iloc[0] if "Mercator" in title else af.iloc[1]
    share_eu = eu.iloc[0] if "Mercator" in title else eu.iloc[1]
    ax.set_title(f"{title}\nAfrica {share:.1f}% of the map, Europe {share_eu:.1f}%",
                 fontsize=11)
from matplotlib.patches import Patch
handles = [Patch(facecolor=c, edgecolor="#777777", lw=0.4, label=l) for c, l in zip(COLORS, LABELS)]
handles.append(Patch(facecolor=NO_DATA, edgecolor="#777777", lw=0.4, label="No data"))
fig.legend(handles=handles, title="Solar share of electricity (%)", loc="lower center", ncol=7,
           frameon=False, fontsize=8.5, title_fontsize=9, bbox_to_anchor=(0.5, 0.05))
fig.suptitle("Solar share of electricity generation, 2023 (Our World in Data / Ember): "
             "Mercator inflates the far north", x=0.01, ha="left", fontsize=12.5, fontweight="bold")
fig.text(0.01, 0.015, SOURCE + " Antarctica left out of both maps. Grey = no 2023 value. "
         "Area shares exclude Antarctica; Natural Earth counts all of Russia as Europe.", fontsize=7.5, color="#555555")
fig.subplots_adjust(left=0.01, right=0.99, top=0.84, bottom=0.16, wspace=0.03)
save(fig, "fig2_mercator_vs_equal_earth")

print("=== Question 2 ===")
print("Share of total map area (%), all map units except Antarctica:")
print(T.fillna("-").to_string())
print("Russia counted in Europe:", europe_russia)
