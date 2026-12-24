"""q1_join_map.py - Question 1: joining data to a world map.

1.1 count the countries with a 2023 solar share; 1.2 join on three keys;
1.3 anti-joins with the best key; 1.4 the focus country; 1.5 Equal Earth map.
Run from the repository root:  python code/q1_join_map.py
"""

import sys
import numpy as np
import matplotlib.pyplot as plt
sys.path.insert(0, "code")
from common import (world, solar, clean, focus, save, class_legend, classify,
                    KEY, EQUAL_EARTH, NO_DATA, SOURCE)

W = world()
d23 = clean(solar(), 2023)

# ---- 1.1 Countries with a 2023 value ------------------------------------------
n_countries = len(d23)

# ---- 1.2 Join three times, once on each key ----------------------------------------
matched = {k: int(W[k].isin(d23["iso_code"]).sum()) for k in ["ISO_A3", "ISO_A3_EH", "ADM0_A3"]}

# ---- 1.3 Anti-joins with the best key (ISO_A3_EH) ---------------------------------
not_antarctica = W["CONTINENT"] != "Antarctica"
map_no_value = W[not_antarctica & ~W[KEY].isin(d23["iso_code"])]
data_no_unit = d23[~d23["iso_code"].isin(W[KEY])].sort_values("population")
iso_a3_misses = W.loc[~W["ISO_A3"].isin(d23["iso_code"]) & W[KEY].isin(d23["iso_code"]), "ADMIN"].tolist()

# ---- 1.4 Focus country ------------------------------------------------------------
f_iso, f_name = focus()
f_row = d23[d23["iso_code"] == f_iso]
f_value = f_row["solar_share_elec"].iloc[0] if len(f_row) else None
f_on_map = bool((W[KEY] == f_iso).any())

# ---- 1.5 Map: Equal Earth, no Antarctica, sequential palette ------------------------
M = W[not_antarctica].merge(d23[["iso_code", "solar_share_elec"]], how="left",
                            left_on=KEY, right_on="iso_code").to_crs(EQUAL_EARTH)
# Classes chosen for a skewed variable (median about 2%, maximum 50%)
BINS = [0, 1, 3, 6, 10, 20, 100]
LABELS = ["under 1", "1 to 3", "3 to 6", "6 to 10", "10 to 20", "20 or more"]
COLORS = plt.get_cmap("YlOrRd")(np.linspace(0.12, 0.95, len(LABELS)))
has = M["solar_share_elec"].notna()
M["cls"] = -1
M.loc[has, "cls"] = classify(M.loc[has, "solar_share_elec"], BINS)

fig, ax = plt.subplots(figsize=(11, 5.9))
M[~has].plot(ax=ax, color=NO_DATA, edgecolor="white", linewidth=0.3)
for i, c in enumerate(COLORS):
    part = M[M["cls"] == i]
    if len(part):
        part.plot(ax=ax, color=c, edgecolor="white", linewidth=0.3)
ax.set_axis_off()
class_legend(ax, COLORS, LABELS, "Solar share of\nelectricity (%)")
ax.set_title("Solar share of electricity generation, 2023 (Our World in Data / Ember)", fontsize=12)
fig.text(0.01, 0.015, SOURCE + "\nProjection: Equal Earth (EPSG:8857). Antarctica left out. "
         f"Joined on {KEY}; grey = no 2023 value (e.g. Ukraine, Lesotho, Western Sahara, Kosovo).",
         fontsize=7.5, color="#555555")
fig.subplots_adjust(left=0.01, right=0.99, top=0.93, bottom=0.08)
save(fig, "fig1_solar_2023_equal_earth")

# ---- Numbers to report ----------------------------------------------------------------
print("=== Question 1 ===")
print(f"1.1 Countries with a 2023 value (aggregates removed): {n_countries}")
print("1.2 Map units (of 177) that receive a value:")
for k, v in matched.items():
    print(f"    {k:10s} {v}")
print(f"    ISO_A3 misses that ISO_A3_EH finds: {iso_a3_misses}")
print(f"1.3 Best key {KEY}. Map units without a value (excluding Antarctica): {len(map_no_value)}")
for _, r in map_no_value.iterrows():
    print(f"    {r['ADMIN']} ({r[KEY]})")
print(f"    Data rows without a map unit: {len(data_no_unit)}")
print("    " + ", ".join(data_no_unit["country"]))
print(f"1.4 Focus country (row {__import__('common').K}): {f_name} ({f_iso}); "
      f"2023 value: {'no value' if f_value is None else round(f_value, 2)}; map unit: {'yes' if f_on_map else 'no'}")
