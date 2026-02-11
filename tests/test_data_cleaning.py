from __future__ import annotations

import pandas as pd

from src.data_cleaning import build_joined_dataset, to_quarterly_labor


def test_to_quarterly_labor_aggregates_monthly_values() -> None:
    labor = pd.DataFrame(
        {
            "date": pd.to_datetime(["2024-01-01", "2024-02-01", "2024-03-01", "2024-04-01"]),
            "employed": [100, 110, 120, 130],
            "unemployed": [10, 10, 10, 10],
            "labor_force": [110, 120, 130, 140],
            "unemployment_rate": [9.09, 8.33, 7.69, 7.14],
        }
    )

    quarterly = to_quarterly_labor(labor)

    q1 = quarterly.loc[quarterly["date"] == pd.Timestamp("2024-01-01")].iloc[0]
    assert round(float(q1["employed"]), 2) == 110.00
    assert round(float(q1["unemployed"]), 2) == 10.00


def test_build_joined_dataset_creates_lag_features() -> None:
    hpi = pd.DataFrame(
        {
            "date": pd.to_datetime(["2024-01-01", "2024-04-01", "2024-07-01"]),
            "hpi": [200, 204, 206],
        }
    )
    labor = pd.DataFrame(
        {
            "date": pd.to_datetime(["2024-01-01", "2024-04-01", "2024-07-01"]),
            "employed": [100, 101, 102],
            "unemployed": [5, 5, 5],
            "labor_force": [105, 106, 107],
            "unemployment_rate": [4.8, 4.7, 4.6],
        }
    )

    joined = build_joined_dataset(hpi, labor)

    assert not joined.empty
    assert "hpi_qoq_pct" in joined.columns
    assert "unemployment_rate_lag1" in joined.columns
    assert "labor_force_lag1" in joined.columns
