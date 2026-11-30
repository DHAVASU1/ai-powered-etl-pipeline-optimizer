import pandas as pd

def run_etl(input_path, output_path):
    df = pd.read_csv(input_path)
    input_rows = len(df)

    # Normalize column names and clean whitespace in text fields.
    df.columns = [c.strip().lower() for c in df.columns]
    for col in df.select_dtypes(include="object").columns:
        df[col] = df[col].astype("string").str.strip()

    df["order_date"] = pd.to_datetime(df["order_date"], errors="coerce")
    df["quantity"] = pd.to_numeric(df["quantity"], errors="coerce")
    df["unit_price"] = pd.to_numeric(df["unit_price"], errors="coerce")
    df["sales_amount"] = pd.to_numeric(df["sales_amount"], errors="coerce")

    # Recalculate the business measure to avoid inconsistent source totals.
    df["sales_amount"] = df["quantity"] * df["unit_price"]
    df = df.drop_duplicates(subset=["order_id"], keep="last")
    df = df.dropna(subset=["order_id", "order_date", "customer_id", "quantity", "unit_price"])
    df = df[df["quantity"] > 0]
    df = df[df["unit_price"] >= 0]
    df["order_year"] = df["order_date"].dt.year
    df["order_month"] = df["order_date"].dt.month
    df.to_csv(output_path, index=False, date_format="%Y-%m-%d")

    return {
        "input_rows": int(input_rows),
        "output_rows": int(len(df)),
        "rows_removed": int(input_rows - len(df)),
        "output_columns": list(df.columns),
    }
