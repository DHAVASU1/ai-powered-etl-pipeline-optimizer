import json
import pandas as pd
import streamlit as st
from src.monitoring import load_runs
from src.anomaly import detect_anomalies
from src.recommendations import generate_recommendations
from src.config import REPORTS_DIR
from src.ollama_explainer import explain_with_ollama

st.set_page_config(page_title="ETL Pipeline Optimizer", page_icon="⚙️", layout="wide")
st.title("⚙️ AI-Powered ETL Pipeline Optimizer")
st.caption("Local demo: ETL observability, data quality, anomaly detection, and explainable recommendations.")

runs = load_runs()
if runs.empty:
    st.info("No pipeline history yet. Run `python run_pipeline.py` from the project folder, then refresh this page.")
    st.stop()

latest = runs.iloc[-1].to_dict()
c1, c2, c3, c4 = st.columns(4)
c1.metric("Total runs", len(runs))
c2.metric("Latest status", str(latest["status"]).upper())
c3.metric("Latest duration", f'{latest["duration_seconds"]:.2f} sec')
c4.metric("Latest output rows", int(latest["output_rows"]))

st.subheader("Pipeline execution history")
chart = runs.copy()
chart["started_at"] = pd.to_datetime(chart["started_at"])
st.line_chart(chart.set_index("started_at")[["duration_seconds"]])

st.subheader("Recent runs")
st.dataframe(runs.tail(20), use_container_width=True, hide_index=True)

st.subheader("Machine-learning anomaly detection")
anomaly = detect_anomalies(runs)
st.write(anomaly["message"])
if anomaly["anomalies"]:
    st.dataframe(pd.DataFrame(anomaly["anomalies"]), use_container_width=True, hide_index=True)

st.subheader("Latest data-quality report")
quality_path = REPORTS_DIR / "quality_report.json"
if quality_path.exists():
    quality = json.loads(quality_path.read_text())
    st.json(quality)
else:
    quality = {}
    st.caption("No quality report is available yet.")

st.subheader("Optimization recommendations")
recommendations = generate_recommendations(latest, quality)
for rec in recommendations:
    st.markdown(f'**{rec["severity"]} · {rec["area"]}**')
    st.write(rec["recommendation"])

with st.expander("Optional local LLM explanation (Ollama)"):
    st.caption("Requires Ollama running locally. This feature is optional; the dashboard works without it.")
    model = st.text_input("Ollama model", value="llama3.2")
    if st.button("Generate local AI explanation"):
        try:
            with st.spinner("Generating explanation locally..."):
                answer = explain_with_ollama(latest, recommendations, model)
            st.write(answer)
        except Exception as exc:
            st.error(f"Could not reach Ollama: {exc}")
