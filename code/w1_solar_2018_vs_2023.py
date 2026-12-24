"""w1_solar_2018_vs_2023.py - World change W1: an earlier year.

Solar share of electricity in 2018 beside the Assignment 3 map of 2023, both in
Equal Earth, with the same palette and the same class limits.
Run from the repository root:  python code/w1_solar_2018_vs_2023.py
"""
import os
import numpy as np
import pandas as pd
import geopandas as gpd
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import Patch

BASE = "https://raw.githubusercontent.com/rafi-amiruddin/DVTE/main/data/"
N = 67
K = ((N - 1) % 217) + 1                      # focus country = row 67
KEY = "ISO_A3_EH"                            # best join key in Assignment 3
NO_DATA = "#D9D9D9"
# Same class limits and colours as Assignment 3, used for BOTH years
BINS = [0, 1, 3, 6, 10, 20, 100]
LABELS = ["under 1", "1 to 3", "3 to 6", "6 to 10", "10 to 20", "20 or more"]
COLORS = plt.get_cmap("YlOrRd")(np.linspace(0.12, 0.95, len(LABELS)))
plt.rcParams.update({"font.family": "DejaVu Sans", "svg.hashsalt": "eco346-lab"})
os.makedirs("figures", exist_ok=True)

W = gpd.read_file(BASE + "geo/world_ne110.gpkg")
s = pd.read_csv(BASE + "external/owid_energy_solar.csv")
focus = pd.read_csv(BASE + "countries.csv").iloc[K - 1]


def year(y):
    """One year's solar shares, without regional and income aggregates."""
    d = s[(s["year"] == y) & s["solar_share_elec"].notna()]
    iso = d["iso_code"].fillna("")
    return d[(iso != "") & ~iso.str.startswith("OWID_")].set_index("iso_code")["solar_share_elec"]


v = {y: year(y) for y in (2018, 2023)}
M = W[W["CONTINENT"] != "Antarctica"].to_crs("EPSG:8857")
fig, axes = plt.subplots(1, 2, figsize=(15, 5.2))
print(f"Focus country (row {K}): {focus['country']} ({focus['iso3']}); "
      f"map unit: {'yes' if (W[KEY] == focus['iso3']).any() else 'no'}")
for ax, y in zip(axes, v):
    val = M[KEY].map(v[y])
    cls = np.where(val.notna(), np.digitize(val, BINS[1:-1]), -1)
    M[cls == -1].plot(ax=ax, color=NO_DATA, edgecolor="white", linewidth=0.3)
    for i, c in enumerate(COLORS):
        if (cls == i).any():
            M[cls == i].plot(ax=ax, color=c, edgecolor="white", linewidth=0.3)
    ax.set_axis_off()
    ax.set_title(f"{y}" + (" (Assignment 3)" if y == 2023 else ""), loc="left", fontweight="bold")
    f = v[y].get(focus["iso3"])
    print(f"{y}: map units with a value {int(W[KEY].isin(v[y].index).sum())}; median {val.median():.2f}%; "
          f"map units per class {[int((cls == i).sum()) for i in range(6)]}; "
          f"focus country: {'no value' if f is None else round(f, 2)}")

handles = [Patch(facecolor=c, edgecolor="#777777", lw=0.4, label=l) for c, l in zip(COLORS, LABELS)]
handles.append(Patch(facecolor=NO_DATA, edgecolor="#777777", lw=0.4, label="No data"))
fig.legend(handles=handles, title="Solar share of electricity (%), same scale on both maps", ncol=7,
           loc="lower center", bbox_to_anchor=(0.5, 0.09), frameon=False, fontsize=9)
fig.suptitle("Solar share of electricity generation, 2018 and 2023", x=0.01, ha="left",
             fontsize=13, fontweight="bold")
fig.text(0.01, 0.02, "Source: Our World in Data (Ember, Energy Institute); boundaries: Natural Earth 1:110m.\n"
         "Projection: Equal Earth (EPSG:8857). Antarctica left out. Joined on ISO_A3_EH.",
         fontsize=7.5, color="#555555")
fig.subplots_adjust(left=0.01, right=0.99, top=0.88, bottom=0.2, wspace=0.02)
fig.savefig("figures/w1_solar_2018_vs_2023.svg", metadata={"Date": None})
