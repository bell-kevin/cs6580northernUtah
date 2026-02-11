from __future__ import annotations

import pandas as pd

from src.train_model import train_and_evaluate


def test_train_and_evaluate_produces_metrics_and_predictions() -> None:
    data = pd.DataFrame(
        {
            "date": pd.date_range("2020-01-01", periods=20, freq="QS"),
            "unemployment_rate_lag1": [6 - i * 0.1 for i in range(20)],
            "labor_force_lag1": [100000 + i * 500 for i in range(20)],
            "hpi_qoq_pct": [1.5 + i * 0.05 for i in range(20)],
        }
    )

    _, preds, metrics = train_and_evaluate(data)

    assert len(preds) == len(data)
    assert {"train", "test"} == set(preds["split"].unique())
    assert "test_mae" in metrics
    assert "coefficients" in metrics
