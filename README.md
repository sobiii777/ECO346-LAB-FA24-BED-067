# ECO346 Lab: one world change (W1), one district change (D1)

**Soban Farooq · FA24-BED-067 · Section A**
ECO346 Data Visualization Techniques for Economists, Fall 2026 (Dr. Rafi Amir-ud-Din)

N = 67. It is odd, so my world change is **W1**. 67 mod 3 = 1, so my district change is **D1**.
Focus country: k = 67, **Micronesia, Fed. Sts. (FSM)**. Focus district: k = 67, **Sialkot (dist_code 235)**.

## How to run

From the repository root (needs internet, the data is read from the course repository):

```
pip install pandas numpy geopandas mapclassify matplotlib
python code/w1_solar_2018_vs_2023.py
python code/d1_fies_5_vs_4.py
```

## W1: An earlier year

![W1](figures/w1_solar_2018_vs_2023.svg)

| | 2018 | 2023 (Assignment 3) |
|---|---:|---:|
| Map units with a value (ISO_A3_EH) | **171** | 169 |
| Micronesia | **no value** | no value |
| Median solar share on the map | 0.42% | 2.22% |
| Map units under 1% | 106 | 65 |
| Map units at 20% or more | 0 | 6 |

Both maps use Equal Earth, the same palette and the same class limits.

**What happened and why:** The 2018 map is much paler. 106 map units were under 1% in 2018, against 65 in 2023, and none had reached 20%. Two more map units have a value in 2018 because Ukraine and Lesotho have no 2023 value. Micronesia stays missing in both years, since changing the year does not give it data or a polygon. The Chapter 7 idea is using **one common scale**: the class limits are the same on both maps, so a darker color really means a higher share. With separate breaks for each year, 2018 could have looked as dark as 2023.

## D1: A stricter threshold

![D1](figures/d1_fies_5_vs_4.svg)

| | 5 or more items | 4 or more items (Assignment 4) |
|---|---|---|
| Fisher–Jenks breaks (%) | **3.91, 8.71, 15.49, 28.64, 49.86** | 7.49, 14.80, 23.03, 31.97, 58.78 |
| Sialkot, share food insecure | **8.29%** | 9.67% |
| Sialkot, class (1 = lowest) | **2** | 2 |

The breaks are the upper limit of each class. Gray areas were not surveyed, and circles mark districts with fewer than 50 households. All shares are in `figures/d1_district_shares.csv`.

**What happened and why:** Every break moved down, because fewer households reach 5 items than 4. Sialkot fell from 9.67% to 8.29% but stayed in class 2. The Chapter 7 idea is **classification**: Fisher–Jenks finds natural gaps in the data, so when the shares fall the breaks fall too, and a class only shows a district's place among the others. Sialkot fell by 1.4 points while the median district fell by 4.4, so it moved up from 77th to 47th highest without changing class. The same color covers different values on the two maps, so the legends must be read.
