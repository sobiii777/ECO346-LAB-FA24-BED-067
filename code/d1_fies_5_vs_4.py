"""d1_fies_5_vs_4.py - District change D1: a stricter threshold.

A household is food insecure at 5+ of the 8 FIES items (left), beside the
Assignment 4 rule of 4+ (right). Each map has its own five Fisher-Jenks classes.
Run from the repository root:  python code/d1_fies_5_vs_4.py
"""
import os
import numpy as np
import pandas as pd
import geopandas as gpd
import mapclassify
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import Patch
from matplotlib.lines import Line2D

BASE = "https://raw.githubusercontent.com/rafi-amiruddin/DVTE/main/data/"
N = 67
K = ((N - 1) % 126) + 1                      # focus district = row 67
ALBERS = "+proj=aea +lat_1=27 +lat_2=35 +lat_0=30 +lon_0=70 +datum=WGS84 +units=m +no_defs"
GREY = "#D9D9D9"
SMALL_N = 50
COLORS = plt.get_cmap("YlOrRd")(np.linspace(0.12, 0.9, 5))
plt.rcParams.update({"font.family": "DejaVu Sans", "svg.hashsalt": "eco346-lab"})
os.makedirs("figures", exist_ok=True)

h = pd.read_csv(BASE + "pslm_hh_subset.csv", usecols=["dist_code", "hhweight", "fies_raw"])
focus = pd.read_csv(BASE + "geo/pslm2019_district_codes.csv").iloc[K - 1]
code = int(focus["dist_code"])
ok = h[h["fies_raw"].notna()]                # missing FIES answers are left out


def shares(cut):
    """Weighted % of households with fies_raw >= cut, for each district."""
    hit = ok["hhweight"].where(ok["fies_raw"] >= cut, 0)
    return 100 * hit.groupby(ok["dist_code"]).sum() / ok.groupby("dist_code")["hhweight"].sum()


T = pd.DataFrame({"share_5plus": shares(5), "share_4plus": shares(4),
                  "n_households": h.groupby("dist_code").size()})
D = gpd.read_file(BASE + "geo/pak_districts_pslm2019.gpkg").to_crs(ALBERS)
D["dist_code"] = D["dist_code"].astype("Int64")
D = D.merge(T, how="left", left_on="dist_code", right_index=True)

fig, axes = plt.subplots(1, 2, figsize=(13, 7.6))
print(f"Focus district (row {K}): {focus['pslm_name'].title()} (dist_code {code})")
for ax, col, title in [(axes[0], "share_5plus", "5 or more items (lab change D1)"),
                       (axes[1], "share_4plus", "4 or more items (Assignment 4)")]:
    fj = mapclassify.FisherJenks(T[col], k=5)
    T["class_" + col[-5:]] = fj.yb + 1
    cls = D["dist_code"].map(pd.Series(fj.yb, index=T.index)).astype("Float64").fillna(-1)
    D[cls == -1].plot(ax=ax, color=GREY, edgecolor="white", linewidth=0.3)
    for i, c in enumerate(COLORS):
        D[cls == i].plot(ax=ax, color=c, edgecolor="white", linewidth=0.3)
    p = D[D["n_households"] < SMALL_N].geometry.representative_point()
    ax.scatter(p.x, p.y, s=26, facecolor="none", edgecolor="#1F2A44", lw=1.2, zorder=5)
    for name in ["Gilgit-Baltistan", "Azad Jammu and Kashmir"]:
        q = D[D["district"] == name].geometry.iloc[0].representative_point()
        ax.text(q.x, q.y, "not\nsurveyed", ha="center", va="center", fontsize=6.5, color="#555555", style="italic")
    edges = [T[col].min()] + list(fj.bins)
    handles = [Patch(facecolor=c, edgecolor="#777777", lw=0.4, label=f"{edges[i]:.1f} to {edges[i + 1]:.1f}")
               for i, c in enumerate(COLORS)]
    handles += [Patch(facecolor=GREY, edgecolor="#777777", lw=0.4, label="not surveyed"),
                Line2D([], [], marker="o", ls="", markersize=6, markerfacecolor="none", markeredgecolor="#1F2A44",
                       markeredgewidth=1.2, label="fewer than 50 households")]
    ax.legend(handles=handles, title="Food-insecure households (%)", loc="lower right", frameon=False,
              fontsize=8, title_fontsize=8.5, alignment="left")
    ax.set_axis_off()
    ax.set_title(title, loc="left", fontweight="bold")
    print(f"{col}: lowest {edges[0]:.2f}; Fisher-Jenks upper breaks {', '.join(f'{b:.2f}' for b in fj.bins)}; "
          f"districts per class {[int(c) for c in fj.counts]}; median {T[col].median():.2f}; "
          f"focus share {T.loc[code, col]:.2f}%, class {int(T.loc[code, 'class_' + col[-5:]])}")

fig.suptitle("Share of households food insecure by district, PSLM 2019-20: a stricter threshold",
             x=0.01, ha="left", fontsize=12.5, fontweight="bold")
fig.text(0.01, 0.015, "Source: PBS, PSLM 2019-20 household file (DVTE subset), survey-weighted (hhweight). "
         "Projection: Albers equal-area conic.\nFive Fisher-Jenks classes computed separately for each map, "
         "so the same color covers different values: read each legend.", fontsize=7.5, color="#555555")
fig.subplots_adjust(left=0.01, right=0.99, top=0.9, bottom=0.08, wspace=0.02)
fig.savefig("figures/d1_fies_5_vs_4.svg", metadata={"Date": None})
T.round(2).to_csv("figures/d1_district_shares.csv")

fall = T["share_4plus"] - T["share_5plus"]
print(f"Fall in points: median {fall.median():.2f}, focus {fall[code]:.2f}; districts falling more than focus: "
      f"{int((fall > fall[code]).sum())} of {len(T)}; changed class: {int((T['class_5plus'] != T['class_4plus']).sum())}; "
      f"rank of focus (1 = highest): {int(T['share_4plus'].rank(ascending=False)[code])} -> {int(T['share_5plus'].rank(ascending=False)[code])}")
