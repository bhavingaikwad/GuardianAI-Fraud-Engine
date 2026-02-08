# 🛡️ GuardianAI: Graph-Based Financial Crime Engine

GuardianAI is a production-grade fraud detection system designed to identify money laundering patterns and "smurfing" (structured) activities within massive transactional datasets.

## 📊 Performance Metrics
Unlike standard models that focus on accuracy, GuardianAI is optimized for **Investigative Recall** to ensure no financial crime goes undetected:
* **Area Under Precision-Recall Curve (AUPRC): 0.9583** — High reliability in extremely imbalanced datasets (0.1% fraud rate).
* **Fraud Recall: 1.00 (100%)** — Identified every instance of known fraud in the test set, minimizing the risk of "Money Mules" slipping through the cracks.
* **Precision: 0.97** — High signal-to-noise ratio, reducing "Alert Fatigue" for forensic investigators.

## 🕵️‍♂️ Forensic Methodology
GuardianAI moves beyond simple amount-based rules by utilizing **Network Topology**:
1. **Graph Engineering:** Using **NetworkX**, I mapped over 6 million transactions as directed edges between accounts.
2. **PageRank Centrality:** The engine calculates the "influence" of every account. High PageRank hubs are flagged as potential **Layering Points** or **Mule Hubs**, even if individual transaction amounts are kept low to avoid traditional bank limits.
3. **XGBoost Classification:** Combines traditional financial features with topological scores to provide a final risk probability.

## 🐳 MLOps & Architecture
The project follows professional engineering standards for portability and deployment:
* **Containerization:** Fully Dockerized for environment parity.
* **Modular Scripts:** Separate pipelines for `preprocess.py`, `identify_mules.py`, and `create_sample.py`.
* **Interactive Dashboard:** A Streamlit-based investigative UI for real-time transaction auditing.

## 🚀 Local Deployment
1. **Activate Environment:** `source venv/bin/activate`
2. **Install:** `pip install -r requirements.txt`
3. **Run Dashboard:** `python -m streamlit run app.py`