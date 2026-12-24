"""common.py - shared by every script in code/ (Assignment 3).

Reads all files straight from the course repository (no local copies),
cleans the OWID solar data, and fixes the map settings used by every figure.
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

# ---- Focus country: k = ((N - 1) mod 217) + 1, the k-th row of countries.csv --
N = 67
K = ((N - 1) % 217) + 1                     # = 67
KEY = "ISO_A3_EH"                           # best join key (see q1_join_map.py)

EQUAL_EARTH = "EPSG:8857"
WEB_MERCATOR = "EPSG:3857"
NO_DATA = "#D9D9D9"                         # neutral grey, not a palette colour
SOURCE = "Source: Our World in Data (Ember, Energy Institute), solar share of electricity; boundaries: Natural Earth 1:110m."

plt.rcParams.update({
    "font.family": "DejaVu Sans", "font.size": 9.5,
    "axes.titlesize": 12, "axes.titleweight": "bold", "axes.titlelocation": "left",
    "svg.hashsalt": "eco346-a3",
})
os.makedirs("figures", exist_ok=True)


def save(fig, name):
    fig.savefig(f"figures/{name}.svg", metadata={"Date": None})
    plt.close(fig)


def world():
    """Natural Earth 1:110m, 177 map units, in longitude/latitude (EPSG:4326)."""
    return gpd.read_file(BASE + "geo/world_ne110.gpkg")


def solar():
    return pd.read_csv(BASE + "external/owid_energy_solar.csv")


def countries():
    return pd.read_csv(BASE + "countries.csv")


def clean(s, year):
    """Rows for one year with a solar share, without regional/income aggregates
    (aggregates have an empty iso_code or one beginning with OWID_)."""
    d = s[(s["year"] == year) & s["solar_share_elec"].notna()]
    iso = d["iso_code"].fillna("")
    return d[(iso != "") & ~iso.str.startswith("OWID_")].copy()


def focus():
    """The focus country: k-th row of countries.csv (1 = first row)."""
    row = countries().iloc[K - 1]
    return row["iso3"], row["country"]


def classify(values, bins):
    """Class number 0..len(bins)-2 for each value: bins[i] <= v < bins[i+1]
    (the last class includes its upper edge)."""
    idx = np.digitize(values, bins[1:-1], right=False)
    return pd.Series(idx, index=values.index)


def class_legend(ax, colors, labels, title, loc="lower left"):
    """Legend with one coloured box per class, plus a grey 'No data' box."""
    from matplotlib.patches import Patch
    handles = [Patch(facecolor=c, edgecolor="#777777", lw=0.4, label=l) for c, l in zip(colors, labels)]
    handles.append(Patch(facecolor=NO_DATA, edgecolor="#777777", lw=0.4, label="No data"))
    ax.legend(handles=handles, title=title, loc=loc, frameon=False, fontsize=8,
              title_fontsize=8.5, alignment="left")


def no_data_note(ax, text="No data", x=0.01, y=0.04):
    """Grey legend box for units without a value."""
    ax.add_patch(plt.Rectangle((x, y), 0.025, 0.035, transform=ax.transAxes,
                               facecolor=NO_DATA, edgecolor="#999999", lw=0.5))
    ax.text(x + 0.033, y + 0.017, text, transform=ax.transAxes, va="center", fontsize=8.5)
