"""Load processed project outputs into PostgreSQL."""
from __future__ import annotations

import os
from pathlib import Path

import pandas as pd
from sqlalchemy import create_engine, text

DATA_PATH = Path("data/processed/northern_utah_housing_labor.csv")
PREDICTIONS_PATH = Path("data/processed/hpi_predictions.csv")


def get_database_url() -> str:
    return os.getenv(
        "DATABASE_URL",
        "postgresql+psycopg2://postgres:postgres@localhost:5432/northern_utah",
    )


def main() -> None:
    engine = create_engine(get_database_url())
    data = pd.read_csv(DATA_PATH, parse_dates=["date"])
    preds = pd.read_csv(PREDICTIONS_PATH, parse_dates=["date"])

    with engine.begin() as connection:
        connection.execute(text("CREATE SCHEMA IF NOT EXISTS analytics"))

    data.to_sql("housing_labor", engine, schema="analytics", if_exists="replace", index=False)
    preds.to_sql("hpi_predictions", engine, schema="analytics", if_exists="replace", index=False)

    with engine.connect() as connection:
        data_count = connection.execute(text("SELECT COUNT(*) FROM analytics.housing_labor")).scalar_one()
        pred_count = connection.execute(text("SELECT COUNT(*) FROM analytics.hpi_predictions")).scalar_one()

    print(f"Loaded analytics.housing_labor rows: {data_count}")
    print(f"Loaded analytics.hpi_predictions rows: {pred_count}")


if __name__ == "__main__":
    main()
