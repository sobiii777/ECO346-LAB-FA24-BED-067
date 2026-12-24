"""q4_focus.py - Question 4: my focus district.

k = ((67 - 1) mod 126) + 1 = 67, the 67th district in pslm2019_district_codes.csv.
Reports its share, households, and class under both schemes, plus a rough
95% interval to judge whether the estimate is reliable.
Run from the repository root:  python code/q4_focus.py
"""

import sys
import numpy as np
import mapclassify
sys.path.insert(0, "code")
from common import district_table, codes, households, K

T = district_table()
c = codes().iloc[K - 1]                      # k-th row (1 = first)
code = int(c["dist_code"])
row = T.loc[code]

q = mapclassify.Quantiles(T["share"], k=5)
j = mapclassify.FisherJenks(T["share"], k=5)
pos = T.index.get_loc(code)
q_class, j_class = int(q.yb[pos]) + 1, int(j.yb[pos]) + 1     # 1 = lowest

# Rough 95% interval. Weights make the sample less informative than its raw
# size, so the Kish effective sample size n_eff = (sum w)^2 / sum w^2 is used.
h = households()
g = h[(h["dist_code"] == code) & h["insecure"].notna()]
n_eff = g["hhweight"].sum() ** 2 / (g["hhweight"] ** 2).sum()
p = row["share"] / 100
se = 100 * np.sqrt(p * (1 - p) / n_eff)
lo, hi = row["share"] - 1.96 * se, row["share"] + 1.96 * se
n_rank = int((T["n_households"] > row["n_households"]).sum()) + 1

print("=== Question 4 ===")
print(f"Focus district (row {K}): {c['pslm_name'].title()} (dist_code {code})")
print(f"Share food insecure: {row['share']:.1f}%  ({row['share']:.2f}%)")
print(f"Households in the file: {int(row['n_households'])}  (with a FIES answer: {int(row['n_fies'])})")
print(f"Class, quantile scheme: {q_class} of 5   (class range "
      f"{([T['share'].min()] + list(q.bins))[q_class - 1]:.2f} to {q.bins[q_class - 1]:.2f})")
print(f"Class, Fisher-Jenks:    {j_class} of 5   (class range "
      f"{([T['share'].min()] + list(j.bins))[j_class - 1]:.2f} to {j.bins[j_class - 1]:.2f})")
print(f"Effective sample size (Kish): {n_eff:.0f}; standard error {se:.1f} pp; "
      f"rough 95% interval {lo:.1f}% to {hi:.1f}%")
print(f"Household count rank: {n_rank} of 126 (1 = largest sample)")
