"""Create a modeling-ready joined dataset for Northern Utah housing and labor data."""
from __future__ import annotations

from pathlib import Path

import pandas as pd

RAW_DIR = Path("data/raw")
INTERIM_DIR = Path("data/interim")
PROCESSED_DIR = Path("data/processed")


def load_hpi(path: Path) -> pd.DataFrame:
    hpi = pd.read_csv(path)
    hpi.columns = ["date", "hpi"]
    hpi["date"] = pd.to_datetime(hpi["date"])
    hpi["hpi"] = pd.to_numeric(hpi["hpi"], errors="coerce")
    return hpi.dropna(subset=["hpi"]).sort_values("date")


def load_labor(path_employed: Path, path_unemployed: Path) -> pd.DataFrame:
    employed = pd.read_csv(path_employed)
    employed.columns = ["date", "employed"]
    unemployed = pd.read_csv(path_unemployed)
    unemployed.columns = ["date", "unemployed"]

    labor = employed.merge(unemployed, on="date", how="inner")
    labor["date"] = pd.to_datetime(labor["date"])
    labor["employed"] = pd.to_numeric(labor["employed"], errors="coerce")
    labor["unemployed"] = pd.to_numeric(labor["unemployed"], errors="coerce")
    labor = labor.dropna(subset=["employed", "unemployed"]).sort_values("date")

    labor["labor_force"] = labor["employed"] + labor["unemployed"]
    labor["unemployment_rate"] = labor["unemployed"] / labor["labor_force"] * 100

    return labor


def to_quarterly_labor(labor_monthly: pd.DataFrame) -> pd.DataFrame:
    quarterly = (
        labor_monthly.set_index("date")
        .resample("QS")[["employed", "unemployed", "labor_force", "unemployment_rate"]]
        .mean()
        .reset_index()
    )
    return quarterly


def build_joined_dataset(hpi: pd.DataFrame, labor_quarterly: pd.DataFrame) -> pd.DataFrame:
    joined = hpi.merge(labor_quarterly, on="date", how="inner")
    joined["hpi_qoq_pct"] = joined["hpi"].pct_change() * 100
    joined["unemployment_rate_lag1"] = joined["unemployment_rate"].shift(1)
    joined["labor_force_lag1"] = joined["labor_force"].shift(1)
    return joined.dropna().reset_index(drop=True)


def main() -> None:
    INTERIM_DIR.mkdir(parents=True, exist_ok=True)
    PROCESSED_DIR.mkdir(parents=True, exist_ok=True)

    hpi = load_hpi(RAW_DIR / "hpi_ogden_clearfield.csv")
    labor = load_labor(
        RAW_DIR / "employed_ogden_clearfield.csv",
        RAW_DIR / "unemployed_ogden_clearfield.csv",
    )

    labor_quarterly = to_quarterly_labor(labor)
    labor_quarterly.to_csv(INTERIM_DIR / "labor_quarterly.csv", index=False)

    joined = build_joined_dataset(hpi, labor_quarterly)
    joined.to_csv(PROCESSED_DIR / "northern_utah_housing_labor.csv", index=False)
    print(f"Wrote {len(joined)} rows to {PROCESSED_DIR / 'northern_utah_housing_labor.csv'}")


if __name__ == "__main__":
    main()
