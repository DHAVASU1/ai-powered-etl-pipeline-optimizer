import pandas as pd

def validate_data(df: pd.DataFrame, expected_columns: list[str]) -> dict:
    missing_columns = [c for c in expected_columns if c not in df.columns]
    missing_cells = int(df[expected_columns].isna().sum().sum()) if not missing_columns else None
    duplicate_rows = int(df.duplicated().sum())
    invalid_quantity = int((pd.to_numeric(df["quantity"], errors="coerce") <= 0).sum()) if "quantity" in df else None
    invalid_price = int((pd.to_numeric(df["unit_price"], errors="coerce") < 0).sum()) if "unit_price" in df else None

    checks = {
        "row_count": int(len(df)),
        "missing_columns": missing_columns,
        "missing_cells": missing_cells,
        "duplicate_rows": duplicate_rows,
        "invalid_quantity_rows": invalid_quantity,
        "invalid_price_rows": invalid_price,
    }
    issue_count = len(missing_columns)
    for key in ("missing_cells", "duplicate_rows", "invalid_quantity_rows", "invalid_price_rows"):
        value = checks[key]
        if value:
            issue_count += int(value)
    checks["issue_count"] = int(issue_count)
    checks["passed"] = issue_count == 0
    return checks
