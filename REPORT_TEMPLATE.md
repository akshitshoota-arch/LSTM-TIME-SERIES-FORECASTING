# Project Report Template

## Title
Multi-Step Electricity Demand Forecasting Using LSTM: Direct vs Recursive Prediction

## Abstract
Write 150–250 words describing the problem, dataset, methods, evaluation and measured findings. Do not claim results before running experiments.

## 1. Introduction
Explain time-series forecasting and why multi-step forecasting differs from one-step prediction. State the research question.

## 2. Dataset
- Source and licence:
- Date range and sampling frequency:
- Number of observations:
- Target variable and unit:
- Missing/duplicate date handling:
- Real or synthetic data?

## 3. Methodology
Describe the chronological split, 30-day input window, 7-day horizon, training-only scaling, direct LSTM, recursive LSTM, Random Forest and seasonal-naive baseline.

## 4. Evaluation
Explain fixed-origin backtesting. At each issue date, only information available on that date may be used as model input. Report MAE/RMSE separately for Days 1–7.

## 5. Results
Insert the CSV outputs and `outputs/forecast_plot.png`. Discuss the measured results, not assumptions.

## 6. Discussion
Discuss error growth by horizon, comparisons with baselines and possible reasons for differences.

## 7. Limitations
Discuss dataset representativeness, absence of prediction intervals, training variation, and the distinction between a prototype and production service.

## 8. Conclusion and Future Work
Summarize evidence. Potential extensions include external variables, probabilistic forecasts, rolling retraining, and validation on multiple datasets.
