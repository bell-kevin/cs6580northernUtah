"""Download open-source Northern Utah datasets from FRED into data/raw."""
from __future__ import annotations

from pathlib import Path

import requests

RAW_DIR = Path("data/raw")

SERIES = {
    "hpi_ogden_clearfield.csv": "ATNHPIUS36260Q",
    "employed_ogden_clearfield.csv": "LAUMT493626000000005",
    "unemployed_ogden_clearfield.csv": "LAUMT493626000000004",
}


def fred_csv_url(series_id: str) -> str:
    return f"https://fred.stlouisfed.org/graph/fredgraph.csv?id={series_id}"


def download_series(series_id: str, destination: Path) -> None:
    response = requests.get(fred_csv_url(series_id), timeout=30)
    response.raise_for_status()
    destination.write_text(response.text, encoding="utf-8")


def main() -> None:
    RAW_DIR.mkdir(parents=True, exist_ok=True)
    for filename, series_id in SERIES.items():
        target_path = RAW_DIR / filename
        download_series(series_id, target_path)
        print(f"Downloaded {series_id} -> {target_path}")


if __name__ == "__main__":
    main()
