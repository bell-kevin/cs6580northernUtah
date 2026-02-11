"""Generate non-binary (SVG) visualizations for project reporting."""
from __future__ import annotations

from pathlib import Path

import matplotlib.pyplot as plt
import pandas as pd

DATA_PATH = Path("data/processed/northern_utah_housing_labor.csv")
PREDICTIONS_PATH = Path("data/processed/hpi_predictions.csv")
RESULTS_DIR = Path("results")


def main() -> None:
    RESULTS_DIR.mkdir(parents=True, exist_ok=True)
    data = pd.read_csv(DATA_PATH, parse_dates=["date"])
    preds = pd.read_csv(PREDICTIONS_PATH, parse_dates=["date"])

    fig, ax1 = plt.subplots(figsize=(10, 5))
    ax1.plot(data["date"], data["hpi"], color="tab:blue", label="HPI")
    ax1.set_ylabel("HPI", color="tab:blue")
    ax2 = ax1.twinx()
    ax2.plot(data["date"], data["unemployment_rate"], color="tab:red", label="Unemployment Rate")
    ax2.set_ylabel("Unemployment Rate (%)", color="tab:red")
    ax1.set_title("Northern Utah HPI vs Unemployment Rate")
    fig.tight_layout()
    fig.savefig(RESULTS_DIR / "hpi_vs_unemployment.svg", format="svg")
    plt.close(fig)

    fig, ax = plt.subplots(figsize=(10, 5))
    ax.plot(preds["date"], preds["actual_hpi_qoq_pct"], label="Actual", color="tab:green")
    ax.plot(preds["date"], preds["predicted_hpi_qoq_pct"], label="Predicted", color="tab:orange")
    ax.set_title("Actual vs Predicted HPI QoQ % Change")
    ax.set_ylabel("Percent")
    ax.legend()
    fig.tight_layout()
    fig.savefig(RESULTS_DIR / "actual_vs_predicted.svg", format="svg")
    plt.close(fig)

    fig, ax = plt.subplots(figsize=(10, 5))
    ax.plot(data["date"], data["unemployment_rate"], color="tab:purple")
    ax.set_title("Ogden-Clearfield Unemployment Rate (Quarterly Average)")
    ax.set_ylabel("Percent")
    fig.tight_layout()
    fig.savefig(RESULTS_DIR / "unemployment_trend.svg", format="svg")
    plt.close(fig)

    print("Generated SVG visualizations in results/")


if __name__ == "__main__":
    main()
