# ECO346 Lab, change W1: Solar power across the world in 2018

**Soban Farooq · FA24-BED-067 · Section A**
ECO346 Data Visualization Techniques for Economists, Fall 2026 (Dr. Rafi Amir-ud-Din)

## What changed (W1)

N = 67 is odd, so my change is W1: Question 1 now maps **2018** instead of 2023. The change is in `code/q1_join_map.py`. Questions 2, 3 and the bonus are the same as in Assignment 3.

| Item | 2023 (Assignment 3) | 2018 (lab) |
|---|---|---|
| Countries with a solar share | 210 | **212** |
| Map units with a value (ISO_A3_EH) | 169 | **171** |
| Map units with no value | 7 | **5** |
| Focus country (Micronesia) | no value | **no value** |

The two extra map units are Ukraine and Lesotho. Both have a 2018 value but no 2023 value.

## Focus country

N = 67, so k = ((67 − 1) mod 217) + 1 = **67**. The 67th row of `countries.csv` is **Micronesia, Fed. Sts. (FSM)**.

## How to reproduce

Language: **Python** (pandas, numpy, geopandas, matplotlib). The scripts read every file directly from the course repository, so an internet connection is needed. From the repository root:

```
pip install pandas numpy geopandas matplotlib
python code/q1_join_map.py
python code/q2_projections.py
python code/q3_change.py
python code/bonus_dorling.py
```

`code/common.py` holds the file links, the cleaning rule for the OWID data and shared map settings. Every figure is saved as SVG in `figures/`. Maps use the Equal Earth projection (EPSG:8857) unless stated, leave out Antarctica, and show countries with no value in grey.

---

## Question 1: Joining data to a world map

![Figure 1](figures/fig1_solar_2018_equal_earth.svg)

| Item | Value |
|---|---|
| 1.1 Countries with a 2018 solar share (aggregates removed) | **212** |
| 1.2 Map units (of 177) with a value, joined on ISO_A3 | **169** |
| 1.2 … on ISO_A3_EH | **171** |
| 1.2 … on ADM0_A3 | **169** |
| 1.3 Best key | **ISO_A3_EH** |
| 1.3 Map units with no value (excluding Antarctica) | **5**: Western Sahara, French Southern and Antarctic Lands, Northern Cyprus, Somaliland, Kosovo |
| 1.3 Data rows with no map unit | **41** |
| 1.4 Focus country 2018 value | **no value** |
| 1.4 Focus country has a map unit | **no** |

The 41 data rows with no map unit: Montserrat, Saint Helena, Saint Pierre and Miquelon, Nauru, Cook Islands, British Virgin Islands, Gibraltar, Turks and Caicos Islands, Saint Kitts and Nevis, American Samoa, Faroe Islands, Bermuda, Cayman Islands, Dominica, Antigua and Barbuda, United States Virgin Islands, Saint Vincent and the Grenadines, Tonga, Aruba, Seychelles, Grenada, Kiribati, Guam, Saint Lucia, Samoa, Sao Tome and Principe, French Polynesia, Barbados, French Guiana, Martinique, Guadeloupe, Maldives, Malta, Cape Verde, Macao, Comoros, Reunion, Mauritius, Bahrain, Singapore, Hong Kong.

**1.3 Why the keys fail.** ISO_A3 misses France and Norway because Natural Earth codes both as -99 in that column. France's map unit also includes French Guiana and Norway's includes Svalbard, so neither matches its official code exactly. ISO_A3_EH fixes this. Most of the 41 data rows with no map unit are small islands and city-states, like Malta, Singapore, Bahrain and the Caribbean islands. The 1:110m map is too coarse to draw them, so they have no polygon at all.

**1.4 Focus country.** Micronesia has no 2018 value in the OWID file and no map unit, because it is a group of small Pacific islands that is too small to be drawn on the 1:110m Natural Earth map.

## Question 2: Projections change what a map says

![Figure 2](figures/fig2_mercator_vs_equal_earth.svg)

Share of total map area (%), all map units except Antarctica:

| Continent | Web Mercator (EPSG:3857) | Equal Earth (EPSG:8857) |
|---|---:|---:|
| Asia | 14.4 | 23.1 |
| Africa | 10.2 | 22.2 |
| North America | 34.6 | 18.1 |
| Europe | 31.1 | 17.1 |
| South America | 6.4 | 13.2 |
| Oceania | 3.3 | 6.3 |
| Seven seas (open ocean) | 0.0 | 0.0 |

Natural Earth counts all of Russia as Europe, which is why Europe's share is so large.

**2.3 Which projection.** A choropleth should use an equal-area projection like Equal Earth. In a choropleth the amount of color a country gets decides how important it looks, so area has to be true. On Web Mercator, Africa covers only 10.2% of the map and Europe 31.1%, but on Equal Earth Africa is 22.2% and Europe 17.1%. Mercator blows up places far from the equator and shrinks Africa to less than half its real share, so many sunny, high-solar countries near the equator get too little ink. Mercator is fine for navigation, not for comparing values.

## Question 3: Mapping change

![Figure 3](figures/fig3_change_2013_2023.svg)

| Item | Value |
|---|---|
| Countries on the map with a change (value in both 2013 and 2023) | **169** |
| Countries showing a fall | **1** (Slovakia, −0.004 pp) |
| Countries with no change at all | 20 |
| Largest increase | **Palestine, +40.00 pp** (0.00% → 40.00%) |
| Change for the focus country | **no change can be computed** |

**3.3 Palette choice.** I used a sequential palette. Of the 169 countries on the map with both years, only one fell, Slovakia, and only by 0.004 percentage points, and 20 did not change. Almost every value is zero or positive, so there is no negative side to show. A diverging palette centered on zero would spend half its colors on falls that don't exist, make Slovakia look like a decline, and leave fewer shades to tell small and large rises apart.

## Bonus: Dorling cartogram

![Bonus](figures/fig_bonus_dorling.svg)

The cartogram shows where people actually are. On the land map, countries under 3% solar cover 56.4% of the map but hold only 33.3% of the people, so the world looks paler than it really is. In the cartogram, India, China and Pakistan, all around 6%, become the biggest shapes, while Russia and Canada shrink. High-solar countries like Namibia and Chile turn out to be tiny in population, which the land map hides.
