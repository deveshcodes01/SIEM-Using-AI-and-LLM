# Python SIEM: AI-Powered Log Analysis and Anomaly Detection

![Python 3.8+](https://img.shields.io/badge/Python-3.8%2B-blue.svg)
![scikit-learn](https://img.shields.io/badge/scikit--learn-Machine%20Learning-orange.svg)
![Pandas](https://img.shields.io/badge/pandas-Data%20Processing-brightgreen.svg)
![Status: Proof of Concept](https://img.shields.io/badge/Status-Proof_of_Concept-yellow.svg)

A lightweight, intelligent Security Information and Event Management (SIEM) module built in Python. This project demonstrates how to move beyond static, rule-based security alerts by utilizing Machine Learning (specifically **Isolation Forests**) to dynamically analyze system logs, establish baselines of normal behavior, and automatically detect suspicious activities like brute-force login attempts.

---

## 📖 Project Overview

Traditional SIEM systems often rely on hardcoded thresholds (e.g., "Alert if > 5 failed logins in 1 minute"). While effective, these rules require constant manual tuning and can easily miss "low and slow" attacks or generate massive alert fatigue. 

This project tackles that problem by implementing an **AI-driven approach**. By reading raw logs and feeding event frequencies into a machine learning model, the system autonomously learns what "normal" network traffic looks like and isolates statistical outliers in real-time.

---

## ✨ Core Features & Capabilities

* **Intelligent Log Parsing:** Custom Python logic to ingest raw, comma-separated log strings and extract vital metadata (timestamps, log levels, event messages, and usernames).
* **Data Structuring with Pandas:** Converts unstructured log data into highly optimized Pandas DataFrames, making it ready for complex time-series analysis and ML ingestion.
* **Realistic Traffic Simulation:** Uses NumPy to generate synthetic network traffic based on a Poisson distribution (simulating normal, random login occurrences), supplemented with injected anomaly spikes for rigorous model testing.
* **Unsupervised Anomaly Detection:** Utilizes `sklearn.ensemble.IsolationForest`. Because it is an unsupervised model, it requires no labeled training data to start detecting threats.
* **Visual Threat Intelligence:** Leverages Matplotlib to plot login attempt time series, visually highlighting detected anomalies in red for quick analyst review.
* **Automated Alerting Trigger:** Automatically identifies the exact indices and values of anomalous events, acting as a trigger point for automated response procedures (e.g., locking accounts, notifying admins).

---

## 🧠 How the Machine Learning Works

This SIEM module uses an **Isolation Forest** algorithm. 



Unlike other models that try to build a complex profile of "normal" behavior, an Isolation Forest explicitly isolates anomalies. It does this by randomly selecting a feature and randomly selecting a split value. Because anomalies are "few and different," they require fewer random splits to be isolated from the rest of the dataset.

* **In our context:** The model looks at the array of `login_attempts` per minute. Normal minutes (e.g., 4, 5, or 6 logins) are tightly clustered. An attacker attempting 50 logins in a minute is an extreme outlier, and the Isolation Forest quickly separates and flags it with a `-1` anomaly score.

---

## 🛠️ Prerequisites & Installation

To run this script locally, you will need Python installed along with the required data science and machine learning libraries.

1. **Clone the repository:**
   ```bash
   git clone [https://github.com/yourusername/Python-AI-SIEM.git](https://github.com/yourusername/Python-AI-SIEM.git)
   cd Python-AI-SIEM
   
   python -m venv venv
source venv/bin/activate  # On Windows use: venv\Scripts\activate

pip install pandas numpy scikit-learn matplotlib

