"""q5_redesign.py - Question 5: critique and redesign of the quantile map.

The most serious weakness of the quantile map is that every district is
coloured with the same confidence, though samples range from 26 to over 300
households. The redesign is a ranked dot plot of all 126 districts with a rough
95% interval for each, coloured by province, so sample size and uncertainty
are visible and the real gaps between districts can be read on one scale.
Run from the repository root:  python code/q5_redesign.py
"""

import sys
import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
from matplotlib.lines import Line2D
sys.path.insert(0, "code")
from common import (district_table, households, weighted_share, codes, save,
                    PROVINCES, SMALL_N, K, SOURCE)

T = district_table().join(codes().set_index("dist_code")["pslm_name"])
h = households()
v = h[h["insecure"].notna()]

# Kish effective sample size and a rough 95% interval for each district
w = v.groupby("dist_code")["hhweight"]
T["n_eff"] = w.sum() ** 2 / v.assign(w2=v["hhweight"] ** 2).groupby("dist_code")["w2"].sum()
p = T["share"] / 100
T["se"] = 100 * np.sqrt(p * (1 - p) / T["n_eff"])
T["lo"] = (T["share"] - 1.96 * T["se"]).clip(lower=0)
T["hi"] = T["share"] + 1.96 * T["se"]
T["prov"] = v.groupby("dist_code")["prov_code"].first()
national = weighted_share(h)

PCOL = {1: "#0072B2", 2: "#009E73", 3: "#E69F00", 4: "#CC79A7"}
T = T.sort_values("share")
focus_code = int(codes().iloc[K - 1]["dist_code"])

fig, ax = plt.subplots(figsize=(9, 19))
y = np.arange(len(T))
for yi, (code, r) in zip(y, T.iterrows()):
    col = PCOL[int(r["prov"])]
    small = r["n_households"] < SMALL_N
    ax.plot([r["lo"], r["hi"]], [yi, yi], color=col, lw=1.2, alpha=0.55)
    ax.plot(r["share"], yi, "o", ms=4.5, color=col,
            markerfacecolor="white" if small else col, markeredgewidth=1.3)
    name = r["pslm_name"].title() + (f"  (n={int(r['n_households'])})" if small else "")
    is_focus = code == focus_code
    ax.text(-1.0, yi, name, ha="right", va="center", fontsize=6.8,
            fontweight="bold" if is_focus else None, color="#D55E00" if is_focus else "#333333")
ax.axvline(national, color="#555555", lw=0.8, ls="--")
ax.text(national + 0.5, len(T) + 0.3, f"Pakistan (surveyed areas) {national:.1f}%", fontsize=8, color="#555555")
ax.set_ylim(-1, len(T) + 1.5)
ax.set_xlim(0, 80)
ax.set_yticks([])
ax.spines[["left", "right", "top"]].set_visible(False)
ax.xaxis.tick_top(); ax.xaxis.set_label_position("top")
ax.set_xlabel("Food-insecure households (%), with rough 95% interval")
ax.grid(axis="x", color="#EEEEEE", lw=0.8)
ax.set_axisbelow(True)
handles = [Line2D([], [], marker="o", ls="-", color=c, ms=5, label=PROVINCES[k]) for k, c in PCOL.items()]
handles.append(Line2D([], [], marker="o", ls="", color="#555555", markerfacecolor="white", ms=5,
                      label=f"fewer than {SMALL_N} households"))
ax.legend(handles=handles, loc="lower right", frameon=False, fontsize=8.5)
fig.suptitle("Food-insecure households by district, PSLM 2019-20 (PBS):\n"
             "ranked, with the uncertainty that the quantile map hides", x=0.01, y=0.995,
             ha="left", fontsize=12, fontweight="bold")
fig.text(0.01, 0.006, SOURCE + "\nShare of households reporting 5+ of 8 FIES items, survey-weighted (hhweight). "
         "Interval: share ± 1.96 standard errors,\nusing the Kish effective sample size (sum of weights squared / sum of squared weights). "
         f"Sialkot (focus district) in orange.", fontsize=7, color="#555555")
fig.subplots_adjust(left=0.24, right=0.97, top=0.94, bottom=0.03)
save(fig, "fig5_redesign_dotplot")

wide = T[T["hi"] - T["lo"] > 25]
print("=== Question 5 ===")
print(f"National weighted share (surveyed areas): {national:.1f}%")
print(f"Interval width: median {(T['hi'] - T['lo']).median():.1f} pp, widest {(T['hi'] - T['lo']).max():.1f} pp")
print(f"Districts whose interval is wider than 25 pp: {len(wide)}: {', '.join(wide['pslm_name'].str.title())}")
print("Top five:", T.tail(5)[["pslm_name", "share", "n_households", "lo", "hi"]].round(1).values.tolist())
top_q = T[T["share"] > T["share"].quantile(0.8)]
print(f"Quantile top class: {len(top_q)} districts; range {top_q['share'].min():.1f} to {top_q['share'].max():.1f}")
