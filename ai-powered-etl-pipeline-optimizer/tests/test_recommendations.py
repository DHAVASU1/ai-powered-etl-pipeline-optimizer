import unittest
from src.recommendations import generate_recommendations

class RecommendationTests(unittest.TestCase):
    def test_slow_run_gets_recommendation(self):
        result = generate_recommendations({"status":"success","duration_seconds":15,"input_rows":100,"output_rows":100})
        self.assertTrue(any(r["area"] == "Execution time" for r in result))

if __name__ == "__main__":
    unittest.main()
