"""q3_change.py - Question 3: mapping change.

3.1 change in solar share, 2013 to 2023, in percentage points; counts;
3.2 the change mapped with a sequential palette (only one country fell, by
almost nothing, so there is no meaningful negative side to show).
Run from the repository root:  python code/q3_change.py
"""

import sys
import numpy as np
import matplotlib.pyplot as plt
sys.path.insert(0, "code")
from common import (world, solar, clean, focus, save, class_legend, classify,
                    KEY, EQUAL_EARTH, NO_DATA, SOURCE)

W = world()
s = solar()
d23, d13 = clean(s, 2023), clean(s, 2013)

# ---- 3.1 Change = 2023 minus 2013, percentage points ------------------------------
ch = d23[["iso_code", "country", "solar_share_elec"]].merge(
    d13[["iso_code", "solar_share_elec"]], on="iso_code", suffixes=("_2023", "_2013"))
ch["change"] = ch["solar_share_elec_2023"] - ch["solar_share_elec_2013"]
on_map = ch[ch["iso_code"].isin(W[KEY])]

n_on_map = len(on_map)
n_fall = int((on_map["change"] < 0).sum())
n_zero = int((on_map["change"] == 0).sum())
top = on_map.loc[on_map["change"].idxmax()]
fallers = on_map[on_map["change"] < 0]
f_iso, f_name = focus()
f_change = ch.loc[ch["iso_code"] == f_iso, "change"]

# ---- 3.2 Map with a sequential palette ------------------------------------------------
M = W[W["CONTINENT"] != "Antarctica"].merge(ch[["iso_code", "change"]], how="left",
                                            left_on=KEY, right_on="iso_code").to_crs(EQUAL_EARTH)
BINS = [-1, 0.001, 2, 5, 10, 20, 100]      # first class: no rise (zero, or the one tiny fall)
LABELS = ["no rise (0 or less)", "0 to 2", "2 to 5", "5 to 10", "10 to 20", "20 or more"]
COLORS = plt.get_cmap("YlGnBu")(np.linspace(0.08, 0.95, len(LABELS)))
has = M["change"].notna()
M["cls"] = -1
M.loc[has, "cls"] = classify(M.loc[has, "change"], BINS)

fig, ax = plt.subplots(figsize=(11, 5.9))
M[~has].plot(ax=ax, color=NO_DATA, edgecolor="white", linewidth=0.3)
for i, c in enumerate(COLORS):
    part = M[M["cls"] == i]
    if len(part):
        part.plot(ax=ax, color=c, edgecolor="white", linewidth=0.3)
ax.set_axis_off()
class_legend(ax, COLORS, LABELS, "Change in solar share,\n2013-2023 (percentage points)")
ax.set_title("Change in solar share of electricity, 2013 to 2023 (Our World in Data / Ember)", fontsize=12)
fig.text(0.01, 0.015, SOURCE + f"\nProjection: Equal Earth (EPSG:8857). Antarctica left out. {n_on_map} countries on the map have both years; "
         f"{n_fall} fell ({', '.join(fallers['country'])}, {fallers['change'].iloc[0]:.3f} pp), {n_zero} did not change. Grey = no value in 2013 or 2023.",
         fontsize=7.5, color="#555555")
fig.subplots_adjust(left=0.01, right=0.99, top=0.93, bottom=0.08)
save(fig, "fig3_change_2013_2023")

print("=== Question 3 ===")
print(f"Countries with a value in both years (all): {len(ch)}")
print(f"Countries on the map with a change: {n_on_map}")
print(f"Countries on the map with a fall: {n_fall}  ({fallers[['country', 'change']].round(3).values.tolist()})")
print(f"Countries on the map with no change (exactly 0): {n_zero}")
print(f"Largest increase: {top['country']} (+{top['change']:.2f} pp: "
      f"{top['solar_share_elec_2013']:.2f}% in 2013 -> {top['solar_share_elec_2023']:.2f}% in 2023)")
print(f"Focus country {f_name}: " + ("no change can be computed" if f_change.empty else f"{f_change.iloc[0]:.2f} pp"))
print("Top five rises:", on_map.nlargest(5, "change")[["country", "change"]].round(2).values.tolist())
