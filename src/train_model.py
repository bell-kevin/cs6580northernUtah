"""Train and evaluate a simple predictive model for HPI quarter-over-quarter change."""
from __future__ import annotations

import json
from pathlib import Path

import pandas as pd
from sklearn.linear_model import LinearRegression
from sklearn.metrics import mean_absolute_error, r2_score

PROCESSED_PATH = Path("data/processed/northern_utah_housing_labor.csv")
PREDICTIONS_PATH = Path("data/processed/hpi_predictions.csv")
METRICS_PATH = Path("results/model_metrics.json")

FEATURE_COLUMNS = ["unemployment_rate_lag1", "labor_force_lag1"]
TARGET_COLUMN = "hpi_qoq_pct"


def train_and_evaluate(data: pd.DataFrame) -> tuple[LinearRegression, pd.DataFrame, dict]:
    train_size = int(len(data) * 0.8)
    train = data.iloc[:train_size].copy()
    test = data.iloc[train_size:].copy()

    model = LinearRegression()
    model.fit(train[FEATURE_COLUMNS], train[TARGET_COLUMN])

    train["predicted_hpi_qoq_pct"] = model.predict(train[FEATURE_COLUMNS])
    test["predicted_hpi_qoq_pct"] = model.predict(test[FEATURE_COLUMNS])
    train["split"] = "train"
    test["split"] = "test"

    predictions = pd.concat([train, test], ignore_index=True)

    metrics = {
        "train_mae": mean_absolute_error(train[TARGET_COLUMN], train["predicted_hpi_qoq_pct"]),
        "test_mae": mean_absolute_error(test[TARGET_COLUMN], test["predicted_hpi_qoq_pct"]),
        "train_r2": r2_score(train[TARGET_COLUMN], train["predicted_hpi_qoq_pct"]),
        "test_r2": r2_score(test[TARGET_COLUMN], test["predicted_hpi_qoq_pct"]),
        "n_rows": len(data),
        "n_train": len(train),
        "n_test": len(test),
        "coefficients": dict(zip(FEATURE_COLUMNS, model.coef_)),
        "intercept": model.intercept_,
    }

    prediction_export = predictions[["date", TARGET_COLUMN, "predicted_hpi_qoq_pct", "split"]].rename(
        columns={TARGET_COLUMN: "actual_hpi_qoq_pct"}
    )

    return model, prediction_export, metrics


def main() -> None:
    data = pd.read_csv(PROCESSED_PATH, parse_dates=["date"])
    _, prediction_export, metrics = train_and_evaluate(data)

    PREDICTIONS_PATH.parent.mkdir(parents=True, exist_ok=True)
    METRICS_PATH.parent.mkdir(parents=True, exist_ok=True)

    prediction_export.to_csv(PREDICTIONS_PATH, index=False)
    METRICS_PATH.write_text(json.dumps(metrics, indent=2), encoding="utf-8")

    print(f"Saved predictions -> {PREDICTIONS_PATH}")
    print(f"Saved metrics -> {METRICS_PATH}")


if __name__ == "__main__":
    main()
