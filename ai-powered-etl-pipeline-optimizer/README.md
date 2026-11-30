# AI-Powered ETL Pipeline Optimizer

An open-source portfolio project that demonstrates ETL development, data-quality validation, pipeline observability, anomaly detection, and explainable optimization recommendations.

> **What is genuinely AI-powered here?** The project uses an Isolation Forest machine-learning model to flag unusual pipeline runs based on execution time, input volume, and error counts. A transparent recommendation engine then explains likely areas to investigate. An optional local Ollama integration can turn those findings into a natural-language incident summary. The project does not automatically rewrite or deploy production pipelines.

## Features

- CSV ingestion and transformation with Python and pandas
- Data-quality checks: missing values, duplicate rows, schema checks
- Run-level metrics stored in SQLite
- Machine-learning anomaly detection using scikit-learn Isolation Forest
- Explainable recommendations for slow or failed runs
- Optional local LLM explanation through Ollama (no paid API)
- Streamlit dashboard for run history, quality results, anomalies, and recommendations
- Optional PySpark transformation example

## Architecture

```text
Sample CSV
   |
   v
Ingestion & schema validation
   |
   v
Data quality checks -----> Quality report
   |
   v
Transformation & output (CSV)
   |
   v
Run metrics -----> SQLite history
   |
   v
Isolation Forest anomaly detection
   |
   v
Recommendation engine -----> Optional Ollama explanation
   |
   v
Streamlit monitoring dashboard
```

## Repository structure

```text
ai-powered-etl-pipeline-optimizer/
├── app.py
├── run_pipeline.py
├── requirements.txt
├── requirements-pyspark.txt
├── .gitignore
├── README.md
├── data/
│   └── raw/
│       └── sales.csv
├── output/
│   └── .gitkeep
├── reports/
│   └── .gitkeep
├── src/
│   ├── __init__.py
│   ├── config.py
│   ├── etl.py
│   ├── quality.py
│   ├── monitoring.py
│   ├── anomaly.py
│   ├── recommendations.py
│   └── ollama_explainer.py
└── optional_pyspark/
    └── pyspark_etl.py
```

## Requirements

- Python 3.10 or newer
- Windows, macOS, or Linux
- Internet access only for installing Python packages
- Optional: Java-compatible PySpark environment for the Spark example
- Optional: Ollama installed locally for LLM-generated explanations

## Quick start

### 1. Clone the repository

```bash
git clone https://github.com/YOUR_USERNAME/ai-powered-etl-pipeline-optimizer.git
cd ai-powered-etl-pipeline-optimizer
```

### 2. Create and activate a virtual environment

Windows:

```powershell
python -m venv .venv
.venv\Scripts\activate
```

macOS/Linux:

```bash
python3 -m venv .venv
source .venv/bin/activate
```

### 3. Install dependencies

```bash
pip install -r requirements.txt
```

### 4. Run the ETL pipeline

```bash
python run_pipeline.py
```

The pipeline writes:
- `output/processed_sales.csv`
- `reports/quality_report.json`
- `reports/run_metrics.json`
- `reports/recommendations.json`
- `reports/anomaly_report.json`

Run it several times to build a run history in `reports/etl_monitor.db`. You can simulate a slow run:

```bash
python run_pipeline.py --simulate-delay 3
```

You can simulate a failed run:

```bash
python run_pipeline.py --simulate-failure
```

### 5. Launch the dashboard

```bash
streamlit run app.py
```

Open the local URL printed by Streamlit.

## How the machine learning works

The monitoring component records metrics for each execution, including:
- Duration in seconds
- Input and output row counts
- Number of quality issues
- Error count
- Timestamp and status

The Isolation Forest model learns a baseline from available run history and flags unusual executions. With too few historical runs, the system reports that there is insufficient history rather than pretending to have a reliable model. For a useful demo, execute the pipeline several times, including one simulated slow run.

## How recommendations work

Recommendations are generated from measurable signals. Examples:
- Slow run: inspect Spark/SQL execution plans, joins, partition sizes, and input-volume changes.
- High duplicate count: inspect source keys and deduplication rules.
- Missing values: review source completeness and null-handling rules.
- Failed run: inspect the recorded error and upstream dependencies.

These are diagnostic suggestions, not proof of root cause. Validate recommendations against the actual execution plan and data.

## Optional local LLM explanation with Ollama

The project works without an LLM. To enable local natural-language explanations:

1. Install Ollama from https://ollama.com/
2. Pull a model, for example:

```bash
ollama pull llama3.2
```

3. Ensure Ollama is running locally.
4. In the dashboard, enable the Ollama explanation and enter `llama3.2`.

The integration sends only the generated run summary and metrics to your local Ollama endpoint. No cloud API key is required.

## Optional PySpark example

The PySpark transformation is provided separately so the core project remains easy to run on a laptop.

```bash
pip install -r requirements-pyspark.txt
python optional_pyspark/pyspark_etl.py
```

A compatible Java runtime is required by PySpark. The script reads the sample CSV and writes transformed output to `output/pyspark_sales`.

## Data dictionary

The sample dataset contains:
- `order_id`: order identifier
- `order_date`: order date
- `customer_id`: customer identifier
- `region`: sales region
- `product`: product name
- `quantity`: units sold
- `unit_price`: unit price
- `sales_amount`: total sales amount

The sample data is synthetic and created for demonstration.

## Testing

Run:

```bash
python -m unittest discover -s tests
```

Tests are included for the data-quality and recommendation logic. If you add your own tests, keep them under a `tests/` folder.

## Limitations and responsible use

- This is a local portfolio/demo implementation, not a production scheduler.
- Isolation Forest needs sufficient historical observations to learn a useful baseline.
- Recommendations are heuristic and should be validated by an engineer.
- The optional LLM may produce incorrect explanations; verify any technical suggestion.
- Do not place confidential or production data in the public repository.

## Suggested GitHub repository description

**AI-powered ETL monitoring and optimization demo using Python, SQL concepts, PySpark, machine-learning anomaly detection, data-quality checks, and an interactive Streamlit dashboard.**

## Suggested topics

`data-engineering` `etl` `python` `pyspark` `machine-learning` `anomaly-detection` `data-quality` `pipeline-monitoring` `streamlit` `sql`

## Resume project entry (use after you run and validate the project)

**AI-Powered ETL Pipeline Optimizer | Python, SQL, PySpark, Scikit-learn**

- Built a local ETL pipeline to ingest, validate, transform, and monitor structured sales data using Python and pandas, with an optional PySpark transformation implementation.
- Implemented data-quality checks for missing values, duplicate records, and schema issues, and persisted execution metrics for pipeline observability.
- Applied an Isolation Forest model to detect unusual pipeline runs based on execution duration, record volumes, and quality/error metrics.
- Developed explainable recommendations for investigating slow or failed runs, with optional local LLM-generated incident summaries using Ollama.
- Created a Streamlit dashboard to explore pipeline history, data-quality results, anomalies, and optimization recommendations.

**Important:** Keep only the tools/features you personally execute and understand. The core ETL uses pandas; the PySpark implementation is an optional separate example.
