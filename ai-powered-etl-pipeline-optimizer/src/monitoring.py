import json
import sqlite3
from datetime import datetime, timezone
from .config import DB_PATH, REPORTS_DIR

def initialize_db():
    REPORTS_DIR.mkdir(parents=True, exist_ok=True)
    with sqlite3.connect(DB_PATH) as conn:
        conn.execute("""
        CREATE TABLE IF NOT EXISTS pipeline_runs (
            run_id TEXT PRIMARY KEY,
            started_at TEXT,
            duration_seconds REAL,
            status TEXT,
            input_rows INTEGER,
            output_rows INTEGER,
            quality_issues INTEGER,
            error_count INTEGER,
            error_message TEXT
        )
        """)

def save_run(metrics: dict):
    initialize_db()
    with sqlite3.connect(DB_PATH) as conn:
        conn.execute("""
        INSERT OR REPLACE INTO pipeline_runs
        VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?)
        """, (
            metrics["run_id"], metrics["started_at"], metrics["duration_seconds"],
            metrics["status"], metrics.get("input_rows", 0), metrics.get("output_rows", 0),
            metrics.get("quality_issues", 0), metrics.get("error_count", 0),
            metrics.get("error_message", "")
        ))
    (REPORTS_DIR / "run_metrics.json").write_text(json.dumps(metrics, indent=2))

def load_runs():
    initialize_db()
    with sqlite3.connect(DB_PATH) as conn:
        import pandas as pd
        return pd.read_sql_query("SELECT * FROM pipeline_runs ORDER BY started_at", conn)
