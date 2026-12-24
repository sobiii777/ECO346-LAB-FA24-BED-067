# ECO346 Lab, change D1: Food insecurity across Pakistan's districts at 5+ FIES items

**Soban Farooq · FA24-BED-067 · Section A**
ECO346 Data Visualization Techniques for Economists, Fall 2026 (Dr. Rafi Amir-ud-Din)

## What changed (D1)

My change is D1: a household now counts as food insecure at **5 or more** FIES items instead of 4 or more. The change is in `code/common.py`, so every question below uses the new rule.

| Sialkot | 4+ (Assignment 4) | 5+ (lab) |
|---|---|---|
| Share food insecure | 9.7% | **8.3%** |
| Class, Fisher–Jenks | 2 | **2** |
| Class, quantile | 2 | **4** |

The share fell because fewer households reach 5 items. The Jenks class stayed the same because the other districts fell too and the breaks moved down with them. The quantile class went up because quantiles only look at rank, and many districts fell more than Sialkot did.

## Focus district

N = 67, so k = ((67 − 1) mod 126) + 1 = **67**. The 67th district in `pslm2019_district_codes.csv` is **Sialkot (dist_code 235)**.

## How to reproduce

Language: **Python** (pandas, numpy, geopandas, mapclassify, matplotlib). The scripts read every file directly from the course repository, so an internet connection is needed. From the repository root:

```
pip install pandas numpy geopandas mapclassify matplotlib
python code/q1_shares_join.py
python code/q2_classifications.py
python code/q3_province.py
python code/q4_focus.py
python code/q5_redesign.py
```

`code/common.py` holds the file links, the food-insecurity rule and the district join. A household is food insecure if it reports 5 or more of the 8 FIES items (`fies_raw >= 5`); households with a missing `fies_raw` are left out of every share. All shares are weighted by `hhweight`. Maps use the **Albers equal-area conic projection** (standard parallels 27°N and 35°N, central meridian 70°E). Every figure is saved as SVG in `figures/`.

---

## Question 1: District shares and the join

| Item | Value |
|---|---|
| Districts with a share | 126 (range 0.0% to 49.9%, median 6.2%) |
| Map units | 133 |
| **Map units that receive a value** | **126** |
| **Districts with fewer than 50 households** | **7** |

The seven districts with fewer than 50 households: Sherani (26), Duki (37), Shaheed Sikandar Abad (37), Lasbela (43), Kohlu (44), Awaran (46), Gwadar (49). All are in Balochistan. The full table of shares and household counts is in `figures/q1_district_shares.csv`.

## Question 2: Two classifications, two stories

![Figure 2](figures/fig2_quantile_vs_jenks.svg)

| Scheme | Break values (%) | Districts per class |
|---|---|---|
| Quantiles | 0.00 – **1.91 – 4.83 – 7.66 – 11.95** – 49.86 | 26, 25, 25, 25, 25 |
| Fisher–Jenks | 0.00 – **3.91 – 8.71 – 15.49 – 28.64** – 49.86 | 43, 42, 25, 14, 2 |

**2.2 Why the maps differ.** They use different break rules. Quantiles put 25 or 26 districts in every class, so the top class runs from 12.0% to 49.9% and makes a quarter of the country look severe. Fisher-Jenks follows natural gaps in the data, so only 16 districts reach the top two classes (above 15.5%). For a reader who wants to see where food insecurity is severe, I would publish the Jenks map, because its darkest colors are kept for truly high values.

## Question 3: Province against district

![Figure 3](figures/fig3_province_vs_district.svg)

| Province | Food-insecure households (%) |
|---|---:|
| Khyber Pakhtunkhwa | **5.0** |
| Punjab (with Islamabad) | **7.7** |
| Sindh | **6.6** |
| Balochistan | **13.9** |

**3.3 What the province map hides.** The province map gives every district its province's average, so it hides the big spread inside each province. Punjab looks fine at 7.7%, but Bahawalnagar is at 21.2%, almost three times that, and nothing on the province map would point to it. Balochistan's 13.9% also mixes Barkhan (49.9%) and Awaran (36.3%) with Sherani at 0.0%. Inside every province the districts range from almost none to around a fifth or more.

## Question 4: My focus district

| Item | Sialkot |
|---|---|
| Share food insecure | **8.3%** (8.29%) |
| Households in the file | **216** (215 with a FIES answer) |
| Class, quantile breaks (1 = lowest) | **4** (7.66 to 11.95) |
| Class, Fisher–Jenks breaks | **2** (3.91 to 8.71) |

**4.2 Is it reliable?** Sialkot's 8.3% is fairly reliable. It comes from 216 households, more than most districts (23rd largest of 126), so it can be colored like any other district. But its rough 95% interval is still about 4.3% to 12.2%, and the value sits close to a break in both schemes (7.66% for quantiles, 8.71% for Jenks), so one or two households could change its class. Readers should be told the sample size and that its class is not exact.

## Question 5: Critique and redesign

**Three weaknesses of the quantile map (Chapter 7 checklist):**

1. **Sample sizes (rates from small samples).** Every district gets a color with the same confidence. Awaran, with only 46 households, gets the darkest color for 36.3%, the second highest value on the map, and seven districts have fewer than 50 households.
2. **Classification.** Quantiles force 25 districts into each class, so the top class lumps together everything from 12.0% to 49.9%. The map shows rank, not size, and hides how far the worst districts are from the rest.
3. **Geometry (area-size bias).** Large, thinly populated Balochistan districts take most of the ink, while small, crowded districts in Punjab and Sindh are hard to see, so the map's overall look follows land, not people.

![Figure 5](figures/fig5_redesign_dotplot.svg)

**5. The redesign.** My redesign is a ranked dot plot of all 126 districts, each with a rough 95% interval and colored by province. It fixes the most serious weakness: the map colors every district with the same confidence. The plot shows that the top of the ranking is uncertain. Awaran's 36.3% comes from only 46 households and its interval runs from about 17% to 56%, and 3 districts have intervals wider than 25 points. It also shows real sizes instead of quantile classes, so the gap between Barkhan (49.9%) and the national 7.3% is clear on one scale, and districts with fewer than 50 households are drawn hollow. What it gives up is geography: you can no longer see where the worst districts are or which ones are neighbors, and with 126 rows it is harder to take in at a glance.
