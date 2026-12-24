"""common.py - shared by every script in code/ (Assignment 4).

Reads the district map, the PSLM household file and the district code list
straight from the course repository, computes the weighted food-insecurity
shares, and fixes the map settings used by every figure.
Registration FA24-BED-067.
"""

import os
import numpy as np
import pandas as pd
import geopandas as gpd
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

BASE = "https://raw.githubusercontent.com/rafi-amiruddin/DVTE/main/data/"

# ---- Focus district: k = ((N - 1) mod 126) + 1, k-th row of the code list -----
N = 67
K = ((N - 1) % 126) + 1                     # = 67

# Equal-area projection for Pakistan: Albers conic, standard parallels 27N and 35N
ALBERS = "+proj=aea +lat_1=27 +lat_2=35 +lat_0=30 +lon_0=70 +datum=WGS84 +units=m +no_defs"
PROJ_TEXT = "Projection: Albers equal-area conic (standard parallels 27°N and 35°N, central meridian 70°E)."
SOURCE = "Source: PBS, PSLM 2019-20 household file (DVTE subset), FIES items; district boundaries matched to PSLM 2019-20 (DVTE)."
NOT_SURVEYED = "#D9D9D9"
PROVINCES = {1: "Khyber Pakhtunkhwa", 2: "Punjab (with Islamabad)", 3: "Sindh", 4: "Balochistan"}
SMALL_N = 50                                 # districts below this are marked

plt.rcParams.update({
    "font.family": "DejaVu Sans", "font.size": 9.5,
    "axes.titlesize": 11.5, "axes.titleweight": "bold", "axes.titlelocation": "left",
    "svg.hashsalt": "eco346-a4",
})
os.makedirs("figures", exist_ok=True)


def save(fig, name):
    fig.savefig(f"figures/{name}.svg", metadata={"Date": None})
    plt.close(fig)


def districts():
    """133 map units: 126 PSLM districts + 5 unsurveyed Balochistan districts + GB + AJK."""
    return gpd.read_file(BASE + "geo/pak_districts_pslm2019.gpkg").to_crs(ALBERS)


def codes():
    return pd.read_csv(BASE + "geo/pslm2019_district_codes.csv")


def households():
    h = pd.read_csv(BASE + "pslm_hh_subset.csv",
                    usecols=["hhid", "prov_code", "dist_code", "hhweight", "fies_raw"])
    # Food insecure = 4 or more of the 8 FIES items. Missing fies_raw stays missing.
    h["insecure"] = np.where(h["fies_raw"].isna(), np.nan, (h["fies_raw"] >= 4).astype(float))
    return h


def weighted_share(g):
    """Survey-weighted share (%) of food-insecure households, missing FIES left out."""
    g = g[g["insecure"].notna()]
    return 100 * np.average(g["insecure"], weights=g["hhweight"])


def district_table():
    """One row per PSLM district: weighted share, households in the file,
    households with a FIES answer."""
    h = households()
    t = pd.DataFrame({
        "share": h.groupby("dist_code").apply(weighted_share, include_groups=False),
        "n_households": h.groupby("dist_code").size(),
        "n_fies": h.groupby("dist_code")["insecure"].count(),
    })
    t.index = t.index.astype(int)
    return t


def joined():
    """District map with the district table joined on dist_code."""
    D = districts()
    T = district_table()
    D["dist_code"] = D["dist_code"].astype("Int64")
    D = D.merge(T, how="left", left_on="dist_code", right_index=True)
    return D


def label_not_surveyed(ax, D):
    """Write 'not surveyed' on GB and AJK, the two large grey areas."""
    for name in ["Gilgit-Baltistan", "Azad Jammu and Kashmir"]:
        g = D[D["district"] == name]
        if len(g):
            p = g.geometry.iloc[0].representative_point()
            ax.text(p.x, p.y, "not\nsurveyed", ha="center", va="center", fontsize=6.5,
                    color="#555555", style="italic")
