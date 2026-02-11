CREATE SCHEMA IF NOT EXISTS analytics;

CREATE TABLE IF NOT EXISTS analytics.housing_labor (
    date DATE PRIMARY KEY,
    hpi DOUBLE PRECISION NOT NULL,
    employed DOUBLE PRECISION NOT NULL,
    unemployed DOUBLE PRECISION NOT NULL,
    labor_force DOUBLE PRECISION NOT NULL,
    unemployment_rate DOUBLE PRECISION NOT NULL,
    hpi_qoq_pct DOUBLE PRECISION NOT NULL,
    unemployment_rate_lag1 DOUBLE PRECISION NOT NULL,
    labor_force_lag1 DOUBLE PRECISION NOT NULL
);

CREATE TABLE IF NOT EXISTS analytics.hpi_predictions (
    date DATE NOT NULL,
    actual_hpi_qoq_pct DOUBLE PRECISION NOT NULL,
    predicted_hpi_qoq_pct DOUBLE PRECISION NOT NULL,
    split TEXT NOT NULL
);
