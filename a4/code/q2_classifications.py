"""q2_classifications.py - Question 2: two classifications, two stories.

The same district shares mapped twice with the same five-colour palette:
quantile breaks (left) and Fisher-Jenks natural breaks (right).
Run from the repository root:  python code/q2_classifications.py
"""

import sys
import numpy as np
import matplotlib.pyplot as plt
import mapclassify
from matplotlib.patches import Patch
from matplotlib.lines import Line2D
sys.path.insert(0, "code")
from common import (joined, save, label_not_surveyed, NOT_SURVEYED, SMALL_N,
                    PROJ_TEXT, SOURCE)

D = joined()
has = D["share"].notna()
vals = D.loc[has, "share"]

# Five classes each. mapclassify gives the UPPER bound of each class.
schemes = {
    "Quantile breaks": mapclassify.Quantiles(vals, k=5),
    "Fisher-Jenks natural breaks": mapclassify.FisherJenks(vals, k=5),
}
COLORS = plt.get_cmap("YlOrRd")(np.linspace(0.12, 0.9, 5))   # same palette for both


def labels(bins, lo):
    edges = [lo] + list(bins)
    return [f"{edges[i]:.1f} to {edges[i + 1]:.1f}" for i in range(5)]


fig, axes = plt.subplots(1, 2, figsize=(13, 7.6))
for ax, (name, sc) in zip(axes, schemes.items()):
    cls = np.full(len(D), -1)
    cls[has.values] = sc.yb
    D[D["share"].isna()].plot(ax=ax, color=NOT_SURVEYED, edgecolor="white", linewidth=0.3)
    for i, c in enumerate(COLORS):
        D[cls == i].plot(ax=ax, color=c, edgecolor="white", linewidth=0.3)
    small = D[D["n_households"] < SMALL_N]
    pts = small.geometry.representative_point()
    ax.scatter(pts.x, pts.y, marker="o", s=26, facecolor="none", edgecolor="#1F2A44", lw=1.2, zorder=5)
    label_not_surveyed(ax, D)
    ax.set_axis_off()
    ax.set_title(name)
    handles = [Patch(facecolor=c, edgecolor="#777777", lw=0.4, label=l)
               for c, l in zip(COLORS, labels(sc.bins, vals.min()))]
    handles += [Patch(facecolor=NOT_SURVEYED, edgecolor="#777777", lw=0.4, label="not surveyed"),
                Line2D([], [], marker="o", ls="", markersize=6, markerfacecolor="none",
                       markeredgecolor="#1F2A44", markeredgewidth=1.2, label=f"fewer than {SMALL_N} households")]
    ax.legend(handles=handles, title="Food-insecure households (%)\n(class counts: "
              + ", ".join(map(str, sc.counts)) + ")", loc="lower right", frameon=False,
              fontsize=8, title_fontsize=8.5, alignment="left")

fig.suptitle("Share of households food insecure (FIES 5+ of 8), by district, PSLM 2019-20 (PBS)",
             x=0.01, ha="left", fontsize=12.5, fontweight="bold")
fig.text(0.01, 0.015, SOURCE + "\n" + PROJ_TEXT + "\nSurvey-weighted (hhweight); households with missing FIES left out. "
         "Not surveyed: Gilgit-Baltistan, Azad Jammu and Kashmir and five Balochistan districts.",
         fontsize=7.5, color="#555555")
fig.subplots_adjust(left=0.01, right=0.99, top=0.9, bottom=0.09, wspace=0.02)
save(fig, "fig2_quantile_vs_jenks")

print("=== Question 2 ===")
for name, sc in schemes.items():
    print(f"{name}: lower edge {vals.min():.2f}; upper bounds {', '.join(f'{b:.2f}' for b in sc.bins)}; "
          f"districts per class {[int(c) for c in sc.counts]}")
