# Multi-Step Electricity Demand Forecasting with LSTM

Portfolio-ready MSc Data Science project comparing direct and recursive multi-step forecasting with Random Forest and seasonal-naive baselines. Includes fixed-origin backtesting, horizon-wise MAE/RMSE, tests, and an optional Streamlit dashboard.

**Important:** The built-in dataset is synthetic demo data, not real electricity measurements. Replace `data/electricity.csv` with a documented real dataset before making real-world claims.

## Setup
Use Python 3.10 or 3.11.

```bash
python -m venv .venv
# Windows: .venv\Scripts\activate
# macOS/Linux: source .venv/bin/activate
pip install -r requirements.txt
```

## Run
```bash
python -m src.run_experiment
pytest -q
streamlit run app.py
```
The first command creates demo data if needed, trains models, and writes results into `outputs/`.

## Design
- 30-day input window and 7-day prediction horizon
- Chronological 80/20 split
- MinMaxScaler fitted only on training observations
- Direct LSTM outputs seven values in one pass
- Recursive LSTM predicts one value at a time and feeds predictions back
- Random Forest multi-output baseline
- Weekly seasonal-naive baseline
- Fixed-origin forecasts from dates in the held-out segment
- MAE/RMSE reported separately for each horizon
- Forecast issue dates saved with predictions

The model is trained only on the training segment. Each backtest origin can use observations available by that issue date, but never future actuals after it. This tests repeated forecasts issued at different origins, not one forecast covering the whole test period.

## Data format
`data/electricity.csv` must have `date` and `value` columns, one daily observation per row. Keep rows chronological; do not shuffle time-series data.

## Limitations
- Synthetic demo results are only a software demonstration.
- No prediction intervals or production monitoring are included.
- Performance depends on dataset quality, seasonal patterns, horizon, and model configuration.
- Record the real dataset source and licence in your report.

## Report
Use `REPORT_TEMPLATE.md` to document the source, preprocessing, experimental design, results, limitations, and future work.

## Resume bullet (only after implementing and running)
**Multi-Step Time-Series Forecasting with LSTM** — Implemented direct and recursive LSTM models for seven-day forecasting; compared them with Random Forest and seasonal-naive baselines using chronological splits, fixed-origin backtesting, and horizon-wise MAE/RMSE. Built a Streamlit dashboard and automated tests for reproducible model review.
