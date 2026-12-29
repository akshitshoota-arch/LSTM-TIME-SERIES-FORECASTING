from pathlib import Path
import pandas as pd
import streamlit as st

st.set_page_config(page_title="LSTM Forecast Review", layout="wide")
st.title("Multi-Step Forecast Review")
st.caption("Review-only prototype. Demo data may be synthetic; predictions are not guaranteed.")

out = Path("outputs")
required = [out / "forecast_predictions.csv", out / "horizon_metrics.csv", out / "summary_metrics.csv"]
if not all(p.exists() for p in required):
    st.warning("Run `python -m src.run_experiment` before launching the dashboard.")
    st.stop()

preds = pd.read_csv(required[0], parse_dates=["forecast_issue_date", "target_date"])
metrics = pd.read_csv(required[1])
summary = pd.read_csv(required[2])

st.subheader("Overall model comparison (lower is better)")
st.dataframe(summary.sort_values("MAE"), use_container_width=True)
col1, col2 = st.columns(2)
with col1:
    model = st.selectbox("Model", sorted(preds["model"].unique()))
with col2:
    dates = sorted(preds["forecast_issue_date"].astype(str).unique())
    issue = st.selectbox("Forecast issue date", dates)

chosen = preds[(preds["model"] == model) & (preds["forecast_issue_date"].astype(str) == issue)]
st.subheader(f"Forecast issued on {issue}")
st.line_chart(chosen.set_index("target_date")[["actual", "prediction"]])
st.subheader("Error by horizon")
m = metrics[metrics["model"] == model].sort_values("horizon_day")
st.bar_chart(m.set_index("horizon_day")[["MAE", "RMSE"]])
st.subheader("Forecast records")
st.dataframe(chosen, use_container_width=True)
