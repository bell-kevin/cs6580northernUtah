# Project Charter

## Project Title
Northern Utah Housing & Labor Pressure Index

## Business Question
Can we predict quarterly home price index movement in the Ogden-Clearfield, UT metro by using local labor market indicators as leading signals?

## Stakeholder
- Northern Utah municipal planners (Ogden / Clearfield corridor)
- Regional housing non-profits and policy analysts
- Local economic development teams

## Success Metrics
### Technical Metrics
- End-to-end reproducible pipeline from raw download to processed model table.
- Holdout **MAE** and **R²** reported in `results/model_metrics.json`.
- Data load into PostgreSQL with row-count checks.

### Business Metrics
- Produce a clear trend view of labor pressure vs. housing prices.
- Deliver a simple model that can be re-run quarterly as new data arrives.
- Provide interpretable output that supports planning discussions.

## Roles
- **Data Engineer:** Build data ingestion, cleaning, and storage workflow.
- **Modeling Lead:** Train and evaluate predictive model.
- **Research Lead:** Validate data provenance and variable definitions.
- **Project Manager:** Maintain repository standards and documentation.

(For this submission, all roles are fulfilled by one contributor.)

## Scope Boundaries
- Focus only on Ogden-Clearfield MSA-level aggregates.
- No proprietary data and no paid APIs.
- No binary visualization artifacts; all chart exports are SVG.
