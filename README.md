# Northern Utah Housing & Labor Pressure Index

## Team
- **Team Name:** Wasatch Data Builders
- **Team Member:** Kevin Bell (solo project implementation)
- **Role Mix:** Data Engineer, Modeling Lead, Project Manager, Documentation Lead

## High-Level Overview
This project builds a full, reproducible data product for the **Ogden-Clearfield metropolitan area in Northern Utah**. It combines two public datasets (housing prices and labor market conditions) into a single analytical pipeline, trains a predictive model, stores outputs in PostgreSQL, and produces non-binary visualization artifacts (SVG files) for reporting.

### Business Question
How strongly do labor market conditions predict near-term housing price changes in Northern Utah, and can this signal be used for planning and policy conversations?

### Datasets (Both Open, Free, No API Key)
1. **FHFA House Price Index for Ogden-Clearfield, UT** via FRED series `ATNHPIUS36260Q`.
2. **BLS Local Area Unemployment Statistics for Ogden-Clearfield, UT (employed + unemployed)** via FRED series `LAUMT493626000000005` and `LAUMT493626000000004`.

These are downloaded as CSV over HTTPS and then transformed into reproducible local assets under `data/`.

## Repository Structure
- `data/raw/`: source extracts downloaded directly from FRED
- `data/interim/`: transformed labor-quarterly data
- `data/processed/`: modeling-ready joined dataset and predictions
- `docs/`: charter and data dictionary
- `notebooks/`: verification notebook proving data ingestion and join
- `results/`: SVG plots and model metrics JSON
- `src/`: production-grade scripts
- `tests/`: unit/integration tests
- `sql/`: PostgreSQL schema

## Quickstart
```bash
python -m venv .venv
source .venv/bin/activate
pip install -e .
python src/data_fetch.py
python src/data_cleaning.py
python src/train_model.py
python src/generate_plots.py
```

## PostgreSQL Load
```bash
export DATABASE_URL='postgresql+psycopg2://postgres:postgres@localhost:5432/northern_utah'
python src/load_postgres.py
```

## Key Outputs
- Joined quarterly dataset: `data/processed/northern_utah_housing_labor.csv`
- Model predictions: `data/processed/hpi_predictions.csv`
- Metrics: `results/model_metrics.json`
- Visuals: `results/hpi_vs_unemployment.svg`, `results/actual_vs_predicted.svg`, `results/unemployment_trend.svg`

## Reproducibility Notes
- Raw source files are immutable once downloaded.
- All transforms are script-driven.
- The pipeline is deterministic and can be re-run end-to-end from scratch.
