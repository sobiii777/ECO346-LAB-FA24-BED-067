# ECO346 Assignment 4: Food insecurity across Pakistan's districts

**Soban Farooq · FA24-BED-067 · Section A**
ECO346 Data Visualization Techniques for Economists, Fall 2026 (Dr. Rafi Amir-ud-Din)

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

`code/common.py` holds the file links, the food-insecurity rule and the district join. A household is food insecure if it reports 4 or more of the 8 FIES items (`fies_raw >= 4`); households with a missing `fies_raw` are left out of every share. All shares are weighted by `hhweight`. Maps use the **Albers equal-area conic projection** (standard parallels 27°N and 35°N, central meridian 70°E). Every figure is saved as SVG in `figures/`.

---

## Question 1: District shares and the join

| Item | Value |
|---|---|
| Districts with a share | 126 (range 0.7% to 58.8%, median 12.3%) |
| Map units | 133 |
| **Map units that receive a value** | **126** |
| **Districts with fewer than 50 households** | **7** |

The seven districts with fewer than 50 households: Sherani (26), Duki (37), Shaheed Sikandar Abad (37), Lasbela (43), Kohlu (44), Awaran (46), Gwadar (49). All are in Balochistan. The full table of shares and household counts is in `figures/q1_district_shares.csv`.

## Question 2: Two classifications, two stories

![Figure 2](figures/fig2_quantile_vs_jenks.svg)

| Scheme | Break values (%) | Districts per class |
|---|---|---|
| Quantiles | 0.66 – **6.37 – 9.72 – 14.33 – 21.06** – 58.78 | 26, 25, 25, 25, 25 |
| Fisher–Jenks | 0.66 – **7.49 – 14.80 – 23.03 – 31.97** – 58.78 | 34, 44, 31, 12, 5 |

**2.2 Why the maps differ.** They use different break rules. Quantiles put 25 or 26 districts in every class, so the top class runs from 21.1% to 58.8% and makes a quarter of the country look severe. Fisher-Jenks follows natural gaps in the data, so only 17 districts reach the top two classes (above 23%). For a reader who wants to see where food insecurity is severe, I would publish the Jenks map, because its darkest colors are kept for truly high values.

## Question 3: Province against district

![Figure 3](figures/fig3_province_vs_district.svg)

| Province | Food-insecure households (%) |
|---|---:|
| Khyber Pakhtunkhwa | **9.0** |
| Punjab (with Islamabad) | **12.7** |
| Sindh | **13.8** |
| Balochistan | **20.9** |

**3.3 What the province map hides.** The province map gives every district its province's average, so it hides the big spread inside each province. Punjab looks fine at 12.7%, but Layyah is at 41.0%, more than three times that, and nothing on the province map would point to it. Balochistan's 20.9% also mixes Awaran (58.8%) and Barkhan (49.9%) with Sherani at 1.9%. Inside every province the districts range from almost none to around a third or more.

## Question 4: My focus district

| Item | Sialkot |
|---|---|
| Share food insecure | **9.7%** (9.67%) |
| Households in the file | **216** (215 with a FIES answer) |
| Class, quantile breaks (1 = lowest) | **2** (6.37 to 9.72) |
| Class, Fisher–Jenks breaks | **2** (7.49 to 14.80) |

**4.2 Is it reliable?** Sialkot's 9.7% is fairly reliable. It comes from 216 households, more than most districts (23rd largest of 126), so it can be colored like any other district. But its rough 95% interval is still about 5.4% to 13.9%, and the value sits just below the quantile break at 9.72%, so one or two households could move it from class 2 to class 3. Readers should be told the sample size and that its class is not exact.

## Question 5: Critique and redesign

**Three weaknesses of the quantile map (Chapter 7 checklist):**

1. **Sample sizes (rates from small samples).** Every district gets a color with the same confidence. Awaran, with only 46 households, gets the darkest color for 58.8%, the highest value on the map, and seven districts have fewer than 50 households.
2. **Classification.** Quantiles force 25 districts into each class, so the top class lumps together everything from 21.1% to 58.8%. The map shows rank, not size, and hides how far the worst districts are from the rest.
3. **Geometry (area-size bias).** Large, thinly populated Balochistan districts take most of the ink, while small, crowded districts in Punjab and Sindh are hard to see, so the map's overall look follows land, not people.

![Figure 5](figures/fig5_redesign_dotplot.svg)

**5. The redesign.** My redesign is a ranked dot plot of all 126 districts, each with a rough 95% interval and colored by province. It fixes the most serious weakness: the map colors every district with the same confidence. The plot shows that the top of the ranking is uncertain. Awaran's 58.8% comes from only 46 households and its interval runs from about 39% to 79%, and 11 districts have intervals wider than 25 points. It also shows real sizes instead of quantile classes, so the gap between Awaran and the national 12.9% is clear on one scale, and districts with fewer than 50 households are drawn hollow. What it gives up is geography: you can no longer see where the worst districts are or which ones are neighbors, and with 126 rows it is harder to take in at a glance.
