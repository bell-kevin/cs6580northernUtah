# Data Dictionary

## Final Joined Dataset: `data/processed/northern_utah_housing_labor.csv`

| Column | Type | Description |
|---|---|---|
| date | date | Quarter start date (YYYY-MM-DD). |
| hpi | float | FHFA all-transactions house price index for Ogden-Clearfield MSA. |
| employed | float | Average monthly employed persons in the quarter. |
| unemployed | float | Average monthly unemployed persons in the quarter. |
| labor_force | float | `employed + unemployed` (quarter-average). |
| unemployment_rate | float | `unemployed / labor_force * 100` (quarter-average percentage). |
| hpi_qoq_pct | float | Quarter-over-quarter percent change in HPI. |
| unemployment_rate_lag1 | float | Previous quarter unemployment rate (feature). |
| labor_force_lag1 | float | Previous quarter labor force level (feature). |

## Prediction Dataset: `data/processed/hpi_predictions.csv`

| Column | Type | Description |
|---|---|---|
| date | date | Quarter start date for each prediction record. |
| actual_hpi_qoq_pct | float | Observed HPI quarter-over-quarter percent change. |
| predicted_hpi_qoq_pct | float | Model-predicted HPI quarter-over-quarter percent change. |
| split | string | `train` or `test` indicating evaluation segment. |
