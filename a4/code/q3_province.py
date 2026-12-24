"""q3_province.py - Question 3: province against district.

3.1 weighted provincial shares from the household file, with districts grouped
into provinces by pslm_prov (Islamabad is in Punjab);
3.2 the province map beside the district map on one common colour scale.
Run from the repository root:  python code/q3_province.py
"""

import sys
import numpy as np
import matplotlib.pyplot as plt
from matplotlib.colors import Normalize
from matplotlib.cm import ScalarMappable
from matplotlib.patches import Patch
sys.path.insert(0, "code")
from common import (joined, households, weighted_share, save, label_not_surveyed,
                    NOT_SURVEYED, PROVINCES, PROJ_TEXT, SOURCE)

D = joined()

# ---- 3.1 Provincial shares from the household file ----------------------------------
# Each household gets its district's pslm_prov from the map table (Islamabad = 2).
prov_of = (D.dropna(subset=["pslm_prov"]).astype({"dist_code": int, "pslm_prov": int})
           .set_index("dist_code")["pslm_prov"])
h = households()
h["pslm_prov"] = h["dist_code"].map(prov_of)
prov_share = h.groupby("pslm_prov").apply(weighted_share, include_groups=False)

# District spread inside each province, for the written answer
spread = D.dropna(subset=["share"]).groupby("pslm_prov")["share"].agg(["min", "max"])

# ---- 3.2 Maps on one common scale ---------------------------------------------------
P = D.dropna(subset=["pslm_prov"]).dissolve(by="pslm_prov").reset_index()
P["share"] = P["pslm_prov"].map(prov_share)

norm = Normalize(vmin=0, vmax=60)                # one scale for both maps
cmap = plt.get_cmap("YlOrRd")
fig, axes = plt.subplots(1, 2, figsize=(13, 7.4))
for ax, title, layer in [(axes[0], "Provinces", P), (axes[1], "Districts", D[D["share"].notna()])]:
    D[D["share"].isna()].plot(ax=ax, color=NOT_SURVEYED, edgecolor="white", linewidth=0.3)
    layer.plot(ax=ax, column="share", cmap=cmap, norm=norm, edgecolor="white",
               linewidth=0.8 if title == "Provinces" else 0.3)
    label_not_surveyed(ax, D)
    ax.set_axis_off()
    ax.set_title(title)
for _, r in P.iterrows():                        # write each province's share on it
    pt = r.geometry.representative_point()
    ax0 = axes[0]
    dx, dy = (-90000, -90000) if int(r["pslm_prov"]) == 1 else (0, 0)   # keep KP label off AJK
    ax0.text(pt.x + dx, pt.y + dy, f"{PROVINCES[int(r['pslm_prov'])].split(' (')[0]}\n{r['share']:.1f}%",
             ha="center", va="center", fontsize=8.5, fontweight="bold", color="#222222")
cax = fig.add_axes([0.3, 0.13, 0.4, 0.022])
cb = fig.colorbar(ScalarMappable(norm=norm, cmap=cmap), cax=cax, orientation="horizontal")
cb.set_label("Food-insecure households (%), same scale on both maps")
cb.outline.set_visible(False)
axes[1].legend(handles=[Patch(facecolor=NOT_SURVEYED, edgecolor="#777777", lw=0.4, label="not surveyed")],
               loc="lower right", frameon=False, fontsize=8.5)
fig.suptitle("Share of households food insecure (FIES 4+ of 8), province vs district, PSLM 2019-20 (PBS)",
             x=0.01, ha="left", fontsize=12.5, fontweight="bold")
fig.text(0.01, 0.015, SOURCE + "\n" + PROJ_TEXT + " Survey-weighted (hhweight). Islamabad grouped with Punjab.",
         fontsize=7.5, color="#555555")
fig.subplots_adjust(left=0.01, right=0.99, top=0.9, bottom=0.18, wspace=0.02)
save(fig, "fig3_province_vs_district")

print("=== Question 3 ===")
for p, v in prov_share.items():
    lo, hi = spread.loc[p]
    print(f"{PROVINCES[int(p)]:26s} {v:.1f}%   (districts range {lo:.1f}% to {hi:.1f}%)")
top = D.dropna(subset=["share"]).sort_values("share", ascending=False)
top["prov_share"] = top["pslm_prov"].map(prov_share)
top["gap"] = top["share"] - top["prov_share"]
print("\nLargest gaps above the provincial average:")
print(top.nlargest(6, "gap")[["district", "pslm_prov", "n_households", "share", "prov_share", "gap"]].round(1).to_string())
