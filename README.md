# 🛡️ Financial Transaction Anomaly Detector (Fraud Detection)

## [🔗 View the Live Interactive App Here](https://fraudprediction-7kba6vvkdcepyb56e9hfzc.streamlit.app/)

## 📌 Business Overview
In high-volume banking operations, fraud detection systems often suffer from **"Alert Fatigue."** Rule-based systems flag too many legitimate transactions (False Positives), wasting manual review hours. 

This project demonstrates a **Machine Learning-driven approach** to fraud detection. By shifting from rigid rules to an **XGBoost classification model**, we can identify sophisticated fraud patterns (like ledger discrepancies and time-based anomalies) while maintaining high precision to reduce operational overhead.

## 🚀 Key Features
* **Live Banking Core:** A stateful Streamlit application that maintains sender/receiver balances.
* **Real-time Fraud Blocking:** The model intercepts and blocks high-risk transactions before funds are moved.
* **Feature Engineering:** Includes custom-built "Ledger Error" features that calculate discrepancies between transaction amounts and account balances.
* **Admin Controls:** A built-in reset function to clear the testing environment and refill account balances.

## 📊 The Data & Methodology
The model was trained on the **PaySim Synthetic Financial Dataset**. 
* **Volume:** Sampled from 6M+ transactions to optimize for web deployment.
* **Class Imbalance:** Fraud represents <0.1% of the data.
* **Feature Engineering:** * `HourOfDay`: Extracted from transaction steps to identify midnight-run anomalies.
    * `errorBalance`: Created to flag mathematical inconsistencies in the ledger.
* **Model:** **XGBoost Classifier** with `scale_pos_weight` to handle the extreme class imbalance.

## 📈 Performance Results
| Metric | Score | Impact |
| :--- | :--- | :--- |
| **Accuracy** | 99.9% | Overall system reliability. |
| **Recall** | **96%** | We successfully catch 96% of all fraudulent attempts. |
| **Precision** | **91%** | 91% of alerts are true fraud, drastically reducing "Alert Fatigue." |



## 🛠️ Tech Stack
* **Language:** Python 3.11
* **Modeling:** XGBoost, Scikit-Learn
* **Deployment:** Streamlit Cloud
* **Data Handling:** Pandas, Joblib

## 🧪 How to Test the App
1.  **Safe Transfer:** Perform a standard transfer (e.g., $500). The app will approve the transaction and update the live balances.
2.  **Insufficient Funds:** Attempt to transfer more than the current balance ($100,000). The built-in **Business Rules Layer** will block the request.
3.  **Simulate Attack:** Toggle the **"Simulate Attack"** switch. This mimics a ledger-freeze attack (common in the PaySim dataset). Submit the transaction and watch the XGBoost model intercept and block the fraud.

---

*Created as part of a professional transition into Data Science and Financial Analytics.*

