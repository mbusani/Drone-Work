"""Signed elevation difference across five PF4 survey stations, 27 April 1976.
Source: Turner et al. (2017), https://doi.org/10.5061/dryad.28g01
"""
import csv
from pathlib import Path

with Path(__file__).with_name("profile.csv").open(newline="", encoding="utf-8") as observations:
    stations = sorted(csv.DictReader(observations), key=lambda row: float(row["chainage_m"]))

first, last = stations[0], stations[-1]
difference = float(last["elevation_m_AHD"]) - float(first["elevation_m_AHD"])
print(f"Endpoint elevation difference across the transect: {difference:+.2f} m")
