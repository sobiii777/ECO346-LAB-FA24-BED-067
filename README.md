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

**Compared with my prediction:** I predicted about the same number of map units, because the map and key are the same, and no value for Micronesia. I was right: 171 map units have a 2018 value, against 169 in 2023. I missed that Ukraine and Lesotho have 2018 values but none for 2023. The Chapter 7 idea is the join: a map unit gets a color only if its key matches a data row for that year, so the count hardly changes and Micronesia stays missing. The 2018 map is still much paler, and the common color scale makes that comparison fair.

## D1: A stricter threshold

![D1](figures/d1_fies_5_vs_4.svg)

| | 5 or more items | 4 or more items (Assignment 4) |
|---|---|---|
| Fisher–Jenks breaks (%) | **3.91, 8.71, 15.49, 28.64, 49.86** | 7.49, 14.80, 23.03, 31.97, 58.78 |
| Sialkot, share food insecure | **8.29%** | 9.67% |
| Sialkot, class (1 = lowest) | **2** | 2 |

The breaks are the upper limit of each class. Gray areas were not surveyed, and circles mark districts with fewer than 50 households. All shares are in `figures/d1_district_shares.csv`.

**Compared with my prediction:** I predicted that Sialkot's share would fall and that it would stay in class 2, because the Jenks breaks would move down too. I was right: the share fell from 9.7% to 8.3%, the breaks moved down, and the class is still 2. I missed how little Sialkot fell: 1.4 points, against 4.4 for the median district. The Chapter 7 idea is classification: Fisher-Jenks breaks come from the data, so a class shows a district's place among the others, not a fixed level.
