def generate_recommendations(metrics: dict, quality: dict | None = None) -> list[dict]:
    quality = quality or {}
    recs = []
    duration = float(metrics.get("duration_seconds", 0))
    input_rows = int(metrics.get("input_rows", 0))
    output_rows = int(metrics.get("output_rows", 0))
    if metrics.get("status") == "failed":
        recs.append({"severity": "High", "area": "Failure diagnosis",
                     "recommendation": "Review the recorded error, source availability, schema changes, file permissions, and upstream dependencies."})
    if duration > 10:
        recs.append({"severity": "Medium", "area": "Execution time",
                     "recommendation": "Compare input volume and stage timings; inspect query plans, expensive joins, repeated scans, and unnecessary transformations."})
    if input_rows and (input_rows - output_rows) / input_rows > 0.10:
        recs.append({"severity": "Medium", "area": "Record loss",
                     "recommendation": "More than 10% of input rows were removed. Review null handling, deduplication keys, and business filtering rules before accepting the output."})
    if quality.get("duplicate_rows", 0):
        recs.append({"severity": "Medium", "area": "Duplicates",
                     "recommendation": "Review source keys and deduplication logic; confirm whether repeated records are duplicates or valid business events."})
    if quality.get("missing_cells", 0):
        recs.append({"severity": "Medium", "area": "Missing values",
                     "recommendation": "Profile columns with missing values and agree on explicit defaults, quarantine, or rejection rules with data owners."})
    if not recs:
        recs.append({"severity": "Info", "area": "Pipeline health",
                     "recommendation": "No threshold-based issue was identified in this run. Continue monitoring trends across multiple executions."})
    return recs
