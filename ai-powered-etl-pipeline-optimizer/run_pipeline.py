import argparse, json, time, uuid
from datetime import datetime, timezone
from src.config import RAW_DATA, OUTPUT_DIR, REPORTS_DIR, EXPECTED_COLUMNS
from src.etl import run_etl
from src.quality import validate_data
from src.monitoring import save_run, load_runs
from src.anomaly import detect_anomalies
from src.recommendations import generate_recommendations
import pandas as pd

def main():
    parser = argparse.ArgumentParser(description="Run the AI-powered ETL optimizer demo.")
    parser.add_argument("--simulate-delay", type=float, default=0, help="Add delay in seconds for demo monitoring.")
    parser.add_argument("--simulate-failure", action="store_true", help="Record a simulated failed run.")
    args = parser.parse_args()

    OUTPUT_DIR.mkdir(exist_ok=True)
    REPORTS_DIR.mkdir(exist_ok=True)
    run_id = str(uuid.uuid4())[:8]
    started = datetime.now(timezone.utc).isoformat()
    start = time.perf_counter()
    metrics = {"run_id": run_id, "started_at": started, "status": "success",
               "input_rows": 0, "output_rows": 0, "quality_issues": 0, "error_count": 0,
               "error_message": ""}

    quality = {}
    try:
        if args.simulate_failure:
            raise RuntimeError("Simulated failure: source connection timeout (demo only).")
        raw = pd.read_csv(RAW_DATA)
        quality = validate_data(raw, EXPECTED_COLUMNS)
        etl_stats = run_etl(RAW_DATA, OUTPUT_DIR / "processed_sales.csv")
        time.sleep(max(0, args.simulate_delay))
        metrics.update({"input_rows": etl_stats["input_rows"], "output_rows": etl_stats["output_rows"],
                        "quality_issues": quality["issue_count"]})
        (REPORTS_DIR / "quality_report.json").write_text(json.dumps(quality, indent=2))
    except Exception as exc:
        metrics.update({"status": "failed", "error_count": 1, "error_message": str(exc)})
    finally:
        metrics["duration_seconds"] = round(time.perf_counter() - start, 3)
        save_run(metrics)

    recommendations = generate_recommendations(metrics, quality)
    (REPORTS_DIR / "recommendations.json").write_text(json.dumps(recommendations, indent=2))
    anomaly_report = detect_anomalies(load_runs())
    (REPORTS_DIR / "anomaly_report.json").write_text(json.dumps(anomaly_report, indent=2, default=str))
    print(json.dumps({"metrics": metrics, "quality": quality, "recommendations": recommendations,
                      "anomaly_report": anomaly_report}, indent=2, default=str))
    if metrics["status"] == "failed":
        raise SystemExit(1)

if __name__ == "__main__":
    main()
