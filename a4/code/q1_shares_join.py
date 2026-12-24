"""q1_shares_join.py - Question 1: district shares and the join.

1.1 survey-weighted share of food-insecure households (fies_raw >= 5) and the
number of households in the file, for each of the 126 PSLM districts;
1.2 join to the district map on dist_code.
Run from the repository root:  python code/q1_shares_join.py
"""

import sys
sys.path.insert(0, "code")
from common import district_table, joined, codes, SMALL_N

T = district_table()
T = T.join(codes().set_index("dist_code")["pslm_name"])
T.round(2).to_csv("figures/q1_district_shares.csv")      # full table, for checking

D = joined()
n_units = len(D)
n_with_value = int(D["share"].notna().sum())
small = T[T["n_households"] < SMALL_N].sort_values("n_households")

print("=== Question 1 ===")
print(f"Districts with a share: {len(T)}  (share range {T['share'].min():.1f}% to "
      f"{T['share'].max():.1f}%, median {T['share'].median():.1f}%)")
print(f"Map units: {n_units}; map units that receive a value: {n_with_value}")
print(f"Districts with fewer than {SMALL_N} households: {len(small)}")
print(small[["pslm_name", "n_households", "share"]].round(1).to_string())
