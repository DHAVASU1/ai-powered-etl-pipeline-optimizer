import pandas as pd
from sklearn.ensemble import IsolationForest

FEATURES = ["duration_seconds", "input_rows", "output_rows", "quality_issues", "error_count"]

def detect_anomalies(runs: pd.DataFrame) -> dict:
    if runs.empty:
        return {"status": "no_data", "message": "No pipeline runs have been recorded yet.", "anomalies": []}
    clean = runs.copy()
    for col in FEATURES:
        clean[col] = pd.to_numeric(clean[col], errors="coerce").fillna(0)
    if len(clean) < 5:
        return {
            "status": "insufficient_history",
            "message": f"At least 5 runs are required; currently {len(clean)} run(s) are available.",
            "anomalies": []
        }
    model = IsolationForest(n_estimators=100, contamination=0.15, random_state=42)
    predictions = model.fit_predict(clean[FEATURES])
    clean["is_anomaly"] = predictions == -1
    anomaly_rows = clean[clean["is_anomaly"]]
    return {
        "status": "completed",
        "message": f"Analysed {len(clean)} runs and flagged {len(anomaly_rows)} unusual run(s).",
        "anomalies": anomaly_rows[["run_id", "started_at", "duration_seconds", "input_rows", "quality_issues", "error_count"]].to_dict("records")
    }
