# 🛡️ FraudShield
### Financial Fraud Detection & Risk Intelligence System

A machine learning-based financial transaction analysis project that identifies potentially fraudulent transactions, estimates fraud probability, stores prediction results in MySQL, and visualises risk insights using Power BI.

## 📌 Project Overview

FraudShield demonstrates how machine learning and data analytics can support financial fraud risk analysis.

The system analyses historical credit card transaction data, trains classification models, evaluates their performance, and stores transaction predictions for further analysis.

## 🎯 Key Features

- Exploratory Data Analysis (EDA)
- Fraud pattern analysis
- Logistic Regression and Random Forest classification
- Fraud probability prediction
- Model performance comparison
- MySQL database integration
- SQL-based transaction analysis
- Interactive Power BI dashboard

## 🧰 Tech Stack

| Technology | Purpose |
|---|---|
| Python | Core programming |
| Pandas & NumPy | Data processing |
| Matplotlib & Seaborn | Data visualisation |
| Scikit-learn | Machine learning |
| Imbalanced-learn | Imbalanced data handling |
| MySQL | Database management |
| PyMySQL | Python-MySQL connection |
| Power BI | Interactive dashboard |

## 📊 Dataset

Credit Card Fraud Detection dataset from the Machine Learning Group at Université Libre de Bruxelles.

- Total transactions: 284,807
- Legitimate: 284,315
- Fraudulent: 492
- Fraud percentage: approximately 0.173%

The dataset contains anonymised transaction features.

## 🤖 Model Performance

Two models were evaluated:

| Metric | Logistic Regression | Random Forest |
|---|---:|---:|
| Precision | 6.10% | 96.00% |
| Recall | 91.84% | 73.47% |
| F1-score | 11.44% | 83.24% |

Random Forest achieved the higher F1-score on the evaluated test set.

## 🗄️ Database Integration

MySQL stores transaction details, predicted results, and fraud probabilities.

SQL queries are used to analyse transaction patterns and identify high-risk records.

## 📈 Power BI Dashboard

The dashboard presents transaction statistics, prediction analysis, fraud distribution, and high-risk transaction records.

## 📁 Project Structure

```text
FraudShield/
│
├── dashboard/
├── datasets/
├── documentation/
├── models/
├── notebooks/
├── screenshots/
├── SQL/
├── SRC/
├── check_dataset.py
└── README.md
```

## ⚙️ Project Limitations

- Uses a historical public dataset.
- Predictions are estimates, not guarantees.
- Uses a demonstration database sample.
- Not connected to live banking systems.
- Not intended for production banking decisions.

## 🚀 Future Improvements

- Real-time transaction analysis
- Model threshold optimisation
- Automated risk alerts
- Model explainability
- Additional machine learning models

## 👨‍💻 Project Purpose

Developed as a portfolio project to demonstrate practical skills in Python, machine learning, financial data analysis, SQL, and business intelligence.

**Project Type:** Academic / Portfolio Prototype

