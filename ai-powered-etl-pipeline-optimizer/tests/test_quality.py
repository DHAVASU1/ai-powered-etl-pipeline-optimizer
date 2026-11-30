import unittest
import pandas as pd
from src.quality import validate_data

class QualityTests(unittest.TestCase):
    def test_detects_duplicate_and_missing(self):
        df = pd.DataFrame({
            "order_id": ["1", "2", "1"], "order_date": ["2025-01-01", "2025-01-01", "2025-01-01"],
            "customer_id": ["A", None, "A"], "region": ["N", "N", "N"], "product": ["P", "P", "P"],
            "quantity": [1, 1, 1], "unit_price": [10, 10, 10], "sales_amount": [10, 10, 10]
        })
        result = validate_data(df, list(df.columns))
        self.assertGreaterEqual(result["duplicate_rows"], 1)
        self.assertGreaterEqual(result["missing_cells"], 1)

if __name__ == "__main__":
    unittest.main()
