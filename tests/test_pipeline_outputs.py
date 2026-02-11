from __future__ import annotations

import json
from pathlib import Path

import pandas as pd


def test_expected_pipeline_outputs_exist() -> None:
    expected_files = [
        Path("data/raw/hpi_ogden_clearfield.csv"),
        Path("data/raw/employed_ogden_clearfield.csv"),
        Path("data/raw/unemployed_ogden_clearfield.csv"),
        Path("data/processed/northern_utah_housing_labor.csv"),
        Path("data/processed/hpi_predictions.csv"),
        Path("results/model_metrics.json"),
    ]

    for file_path in expected_files:
        assert file_path.exists(), f"Missing expected file: {file_path}"


def test_processed_dataset_has_required_columns() -> None:
    data = pd.read_csv("data/processed/northern_utah_housing_labor.csv")
    required = {
        "date",
        "hpi",
        "employed",
        "unemployed",
        "labor_force",
        "unemployment_rate",
        "hpi_qoq_pct",
        "unemployment_rate_lag1",
        "labor_force_lag1",
    }
    assert required.issubset(set(data.columns))


def test_metrics_json_contains_holdout_fields() -> None:
    metrics = json.loads(Path("results/model_metrics.json").read_text(encoding="utf-8"))
    for key in ["train_mae", "test_mae", "train_r2", "test_r2", "n_rows", "n_train", "n_test"]:
        assert key in metrics
