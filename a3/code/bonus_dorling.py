"""bonus_dorling.py - Bonus: Dorling cartogram of the 2023 solar share.

Each country is a circle whose AREA is proportional to its 2023 population
(wdi_multi.csv), coloured by its 2023 solar share. Circles start at each
country's position on the Equal Earth map and are pushed apart until they no
longer overlap, while a weak pull keeps each one near its true place.
Run from the repository root:  python code/bonus_dorling.py
"""

import sys
import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
from matplotlib.patches import Circle
sys.path.insert(0, "code")
from common import (world, solar, clean, save, class_legend, classify, BASE,
                    KEY, EQUAL_EARTH, NO_DATA, SOURCE)

W = world()
W = W[W["CONTINENT"] != "Antarctica"].to_crs(EQUAL_EARTH)
d23 = clean(solar(), 2023)
pop = pd.read_csv(BASE + "wdi_multi.csv", usecols=["iso3", "year", "pop"])
pop = pop[(pop["year"] == 2023) & pop["pop"].notna()].set_index("iso3")["pop"]

D = W[[KEY, "ADMIN", "geometry"]].copy()
D["pop"] = D[KEY].map(pop)
D = D[D["pop"].notna()].copy()                       # a circle needs a population
D["share"] = D[KEY].map(d23.set_index("iso_code")["solar_share_elec"])
pts = D.geometry.representative_point()             # a point inside each country
xy = np.c_[pts.x, pts.y] / 1000.0                    # kilometres
home = xy.copy()

# radius: area proportional to population; the largest circle about 1,900 km
r = np.sqrt(D["pop"].values / D["pop"].max()) * 1900.0

# ---- Dorling layout: push overlapping circles apart, pull gently home ------------
for it in range(3000):
    diff = xy[:, None, :] - xy[None, :, :]           # pairwise vectors
    dist = np.sqrt((diff ** 2).sum(-1)) + 1e-9
    overlap = (r[:, None] + r[None, :]) - dist        # > 0 where circles overlap
    np.fill_diagonal(overlap, 0)
    overlap = np.clip(overlap, 0, None)
    push = (diff / dist[..., None] * overlap[..., None]).sum(1) * 0.25
    pull = (home - xy) * 0.01
    xy += push + pull
    if overlap.max() < 1:                             # no overlap left (under 1 km)
        break

BINS = [0, 1, 3, 6, 10, 20, 100]
LABELS = ["under 1", "1 to 3", "3 to 6", "6 to 10", "10 to 20", "20 or more"]
COLORS = plt.get_cmap("YlOrRd")(np.linspace(0.12, 0.95, len(LABELS)))
has = D["share"].notna().values
cls = np.full(len(D), -1)
cls[has] = classify(D.loc[has, "share"], BINS).values

fig, ax = plt.subplots(figsize=(11, 6.2))
for (x, y), rad, c in zip(xy, r, cls):
    ax.add_patch(Circle((x, y), rad, facecolor=NO_DATA if c < 0 else COLORS[c],
                        edgecolor="white", lw=0.4))
# label the twelve most populous countries
big = np.argsort(-D["pop"].values)[:12]
for i in big:
    ax.text(xy[i, 0], xy[i, 1], D[KEY].iloc[i], ha="center", va="center", fontsize=7.5,
            color="white" if cls[i] >= 3 else "#222222", fontweight="bold")
ax.set_xlim(xy[:, 0].min() - 2500, xy[:, 0].max() + 2500)
ax.set_ylim(xy[:, 1].min() - 2500, xy[:, 1].max() + 2500)
ax.set_aspect("equal")
ax.set_axis_off()
class_legend(ax, COLORS, LABELS, "Solar share of\nelectricity (%)")
ax.set_title("Solar share of electricity, 2023, with countries sized by population\n"
             "(Our World in Data / Ember; population: World Bank WDI)", fontsize=11.5)
fig.text(0.01, 0.015, SOURCE + "\nDorling cartogram: circle area proportional to 2023 population (WDI); "
         "circles start at each country's place on the Equal Earth map (EPSG:8857). Antarctica left out.",
         fontsize=7.5, color="#555555")
fig.subplots_adjust(left=0.01, right=0.99, top=0.9, bottom=0.08)
save(fig, "fig_bonus_dorling")

# ---- Numbers for the written answer ------------------------------------------------
tot = D["pop"].sum()
low = D.loc[has & (D["share"].values < 3), "pop"].sum()
area = W.set_index(KEY).area
area_low = area[D.loc[has & (D["share"].values < 3), KEY]].sum()
print("=== Bonus ===")
print(f"Circles drawn: {len(D)}; layout stopped after {it + 1} steps; largest overlap left {overlap.max():.1f} km")
print(f"Population in countries under 3% solar: {100 * low / tot:.1f}% of people; "
      f"their share of land on the map: {100 * area_low / area[D[KEY]].sum():.1f}%")
for c in ["IND", "PAK", "CHN", "USA", "AUS", "CHL", "NAM", "NGA", "IDN"]:
    if c in set(D[KEY]):
        row = D[D[KEY] == c].iloc[0]
        print(f"  {c}: share {row['share']:.1f}%, population {row['pop'] / 1e6:.0f} million")
