<div align="center">

# ⚡ AI-Powered ETL Pipeline Optimizer

### Monitor • Validate • Detect Anomalies • Improve ETL Reliability

A portfolio project demonstrating ETL processing, data-quality checks, pipeline monitoring, anomaly detection, and optional local-LLM explanations.

<p>
  <img src="https://img.shields.io/badge/Python-3.10%2B-blue?logo=python&logoColor=white" alt="Python">
  <img src="https://img.shields.io/badge/ETL-Pipeline-orange" alt="ETL">
  <img src="https://img.shields.io/badge/Machine%20Learning-Isolation%20Forest-purple" alt="Machine Learning">
  <img src="https://img.shields.io/badge/Dashboard-Streamlit-ff4b4b?logo=streamlit&logoColor=white" alt="Streamlit">
  <img src="https://img.shields.io/badge/LLM-Ollama%20(optional)-black" alt="Ollama">
  <img src="https://img.shields.io/badge/License-MIT-green" alt="License">
</p>

[🚀 Quick Start](#-quick-start) ·
[🏗️ Architecture](#️-architecture) ·
[✨ Features](#-features) ·
[📊 Dashboard](#-dashboard) ·
[🧪 Run Tests](#-run-tests) ·
[🗺️ Roadmap](#️-roadmap)

</div>

---

## 📌 Project Overview

The **AI-Powered ETL Pipeline Optimizer** is a local, learning-focused project that processes sample sales data and provides visibility into pipeline execution.

It combines:
- **ETL processing:** reads raw CSV data, validates it, transforms it, and writes processed output.
- **Data quality:** checks for missing values, duplicates, required columns, and invalid quantity or price values.
- **Pipeline monitoring:** records run metrics and execution history in SQLite.
- **Anomaly detection:** uses Scikit-learn's Isolation Forest to flag unusual pipeline runs after enough run history is collected.
- **Optimization suggestions:** applies rule-based checks to suggest areas to investigate.
- **Optional AI explanation:** can send run information to a locally running Ollama model to generate a plain-language explanation.

> **Important:** This project provides monitoring and suggestions; it does not automatically rewrite or tune production ETL code. The core pipeline uses Python and pandas. A separate optional PySpark example is included.

## ✨ Features

| Feature | What it does |
|---|---|
| CSV ingestion | Loads sample raw sales data |
| Data validation | Checks missing values, duplicates, schema, and invalid values |
| ETL transformation | Cleans and prepares data for output |
| Pipeline metrics | Tracks run duration, row counts, and quality results |
| SQLite history | Stores pipeline execution records locally |
| Anomaly detection | Uses Isolation Forest to identify unusual runs |
| Recommendations | Produces rule-based suggestions based on run metrics |
| Streamlit dashboard | Displays pipeline history, quality results, and recommendations |
| Local LLM support | Optional Ollama-based explanation; no hosted LLM API required |
| Optional PySpark | Separate example for Spark-based processing |

## 🏗️ Architecture

```mermaid
flowchart TD
    A["Raw Sales CSV"] --> B["Python ETL Pipeline"]
    B --> C["Data Quality Checks"]
    C --> D["Cleaned / Transformed Data"]
    D --> E["Processed CSV Output"]
    B --> F["Pipeline Metrics"]
    F --> G["SQLite Run History"]
    G --> H["Isolation Forest Anomaly Detection"]
    G --> I["Rule-Based Recommendations"]
    H --> J["Streamlit Dashboard"]
    I --> J
    J -. "Optional explanation request" .-> K["Local Ollama LLM"]
```

## 🧰 Technology Stack

- **Language:** Python
- **Data processing:** pandas, NumPy
- **Machine learning:** Scikit-learn (Isolation Forest)
- **Dashboard:** Streamlit
- **Metadata storage:** SQLite
- **Optional distributed processing:** PySpark
- **Optional local LLM:** Ollama

## 📁 Project Structure

```text
ai-powered-etl-pipeline-optimizer/
├── data/
│   └── raw/
│       └── sales.csv
├── optional_pyspark/
│   └── pyspark_etl.py
├── output/
├── reports/
├── src/
│   ├── anomaly.py
│   ├── config.py
│   ├── etl.py
│   ├── monitoring.py
│   ├── ollama_explainer.py
│   ├── quality.py
│   └── recommendations.py
├── tests/
│   ├── test_quality.py
│   └── test_recommendations.py
├── app.py
├── run_pipeline.py
├── requirements.txt
└── README.md
```

## 🚀 Quick Start

### 1. Clone the repository

```bash
git clone https://github.com/DHAVASU1/ai-powered-etl-pipeline-optimizer.git
cd ai-powered-etl-pipeline-optimizer
```

### 2. Create and activate a virtual environment (recommended)

**Windows**
```bash
python -m venv .venv
.venv\Scripts\activate
```

**macOS / Linux**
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

The pipeline reads the sample data and writes processed output and run reports to the project folders.

### 5. Launch the dashboard

```bash
streamlit run app.py
```

Open the local URL printed in your terminal by Streamlit.

## 📊 Dashboard

The Streamlit dashboard is intended to help you inspect:
- Pipeline run history and execution metrics
- Input and output record counts
- Data-quality findings
- Anomaly detection results (once sufficient run history exists)
- Optimization recommendations
- Optional local-LLM explanations, when Ollama is configured

<details>
<summary><strong>📸 Add your dashboard screenshots here</strong></summary>

After running the project, capture screenshots of your actual dashboard and upload them to a folder such as `docs/images/`. Then add them here, for example:

```markdown
![Pipeline dashboard](docs/images/dashboard.png)
![Quality report](docs/images/quality-report.png)
```

Only add screenshots captured from a successful local run. Do not use mock screenshots as evidence of execution.

</details>

## 🤖 How the AI / ML Part Works

This project uses machine learning and an optional local language model for different purposes:

1. **Anomaly detection:** Isolation Forest examines pipeline-run metrics and flags runs that look unusual compared with the recorded history. It needs multiple runs before results become useful.
2. **Recommendations:** a rule-based component checks metrics such as slow execution, record loss, duplicates, missing values, or failed runs and suggests what to investigate.
3. **Optional LLM explanation:** if Ollama is installed and running, the project can request a natural-language explanation of pipeline results from a local model.

<details>
<summary><strong>Configure optional Ollama support</strong></summary>

1. Install Ollama from [ollama.com](https://ollama.com/).
2. Download a model supported by your local Ollama installation, for example:

   ```bash
   ollama pull llama3.2
   ```

3. Start Ollama:

   ```bash
   ollama serve
   ```

4. Use the optional explanation feature in the dashboard if it is enabled in your local setup.

Ollama is optional. The ETL pipeline and dashboard's core features do not require it.

</details>

## ⚙️ Optional PySpark Example

The `optional_pyspark/` folder contains a separate PySpark ETL example. It is not required for the default pandas-based pipeline.

Install its dependencies separately and ensure Java and Spark are configured correctly before running it:

```bash
pip install -r requirements-pyspark.txt
```

Refer to the PySpark script and your local Spark environment configuration for execution details.

## 🧪 Run Tests

Install the project dependencies, then run:

```bash
python -m pytest
```

If `pytest` is not installed in your environment:

```bash
pip install pytest
python -m pytest
```

## 🔍 Try Different Pipeline Scenarios

The runner includes options to help explore monitoring behaviour. Check the available options first:

```bash
python run_pipeline.py --help
```

For example, the project may support simulated delay or failure options. Use only the options shown by your local `--help` output.

## 🔐 Data & Privacy

- The included sales CSV is sample project data.
- Run history is stored locally in SQLite.
- Optional Ollama explanations use a locally running model.
- Do not add real customer, company, or confidential production data to this public repository.

## 🗺️ Roadmap

- [ ] Add screenshots from a verified local dashboard run
- [ ] Add more data-quality rules and configurable thresholds
- [ ] Add structured logging and richer run-level diagnostics
- [ ] Extend the PySpark example and document its execution environment
- [ ] Add CI checks for automated testing

## 👩‍💻 Author

**Suvarna Dhavale**  
Data Engineer | Python | SQL | PySpark | Azure Databricks

- GitHub: [@DHAVASU1](https://github.com/DHAVASU1)
- LinkedIn: [Suvarna Dhavale](https://www.linkedin.com/in/suvarna-dhavale-00ba65229/)

---

<div align="center">

**If you find this project useful, consider giving the repository a ⭐**

Made as a hands-on Data Engineering portfolio project.

</div>
