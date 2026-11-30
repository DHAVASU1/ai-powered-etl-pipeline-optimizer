from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
RAW_DATA = ROOT / "data" / "raw" / "sales.csv"
OUTPUT_DIR = ROOT / "output"
REPORTS_DIR = ROOT / "reports"
DB_PATH = REPORTS_DIR / "etl_monitor.db"

EXPECTED_COLUMNS = [
    "order_id", "order_date", "customer_id", "region",
    "product", "quantity", "unit_price", "sales_amount"
]
