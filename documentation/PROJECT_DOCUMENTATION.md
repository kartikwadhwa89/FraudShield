# FraudShield
## Financial Fraud Detection & Risk Intelligence System

### 1. Project Overview
FraudShield is a machine learning-based financial transaction analysis system designed to identify potentially fraudulent transactions.

It analyses transaction data, estimates fraud probability, stores prediction results in a MySQL database, and presents insights through an interactive Power BI dashboard.

### 2. Problem Statement
Financial fraud detection is challenging because fraudulent transactions represent a very small proportion of total transactions.

FraudShield explores how machine learning can help identify suspicious transaction patterns and support better risk analysis.

### 3. Project Objectives
- Analyse financial transaction data.
- Identify patterns associated with fraudulent transactions.
- Train and compare machine learning models.
- Estimate the probability of potential fraud.
- Store transaction predictions in MySQL.
- Generate insights through SQL queries and Power BI.

### 4. Technologies Used
- Python
- Pandas and NumPy
- Matplotlib and Seaborn
- Scikit-learn
- Imbalanced-learn
- MySQL
- PyMySQL
- Power BI
- Git and GitHub

### 5. Dataset Description
The project uses the Credit Card Fraud Detection dataset from the Machine Learning Group at Université Libre de Bruxelles (ULB).

Dataset details:
- Total transactions: 284,807
- Legitimate transactions: 284,315
- Fraudulent transactions: 492
- Total features: 30
- Target column: Class

The dataset contains anonymised numerical features V1–V28, along with Time and Amount.

The dataset is highly imbalanced, with fraudulent transactions representing approximately 0.173% of all records.

### 6. Exploratory Data Analysis
The dataset was examined to understand:
- Transaction distribution.
- Fraud versus legitimate transaction frequency.
- Transaction amount distribution.
- Missing values.
- Differences in anonymised feature patterns.

No missing values were found.

The analysis also highlighted why transaction amount alone cannot reliably identify fraudulent activity.

### 7. Machine Learning Models
Two classification models were trained and evaluated:

**Logistic Regression**
- Precision: 6.10%
- Recall: 91.84%
- F1-score: 11.44%

**Random Forest**
- Precision: 96.00%
- Recall: 73.47%
- F1-score: 83.24%

Random Forest was selected as the leading model based on its F1-score in the evaluated test set.

Logistic Regression achieved higher recall but generated substantially more false positives.

### 8. Model Evaluation
Random Forest confusion matrix:

| Metric | Result |
|---|---:|
| True Negatives | 56,861 |
| False Positives | 3 |
| False Negatives | 26 |
| True Positives | 72 |

The evaluation demonstrates the trade-off between identifying fraudulent transactions and avoiding false alerts.

### 9. Prediction System
The prediction module loads the trained Random Forest model and calculates the estimated fraud probability for a transaction.

It produces a result indicating whether a transaction is potentially fraudulent or likely legitimate.

This is a demonstration system and not a real-time banking fraud prevention service.

### 10. MySQL Integration
A MySQL database named `fraudshield` was created.

The `transactions` table stores:
- Transaction ID
- Transaction time
- Transaction amount
- Fraud probability
- Predicted result
- Actual result

A sample of 100 transactions was inserted for SQL analysis.

### 11. SQL Analysis
SQL queries were used to:
- Count fraudulent and legitimate transactions.
- Compare actual and predicted results.
- Identify high-risk transactions.
- Analyse average transaction amounts.
- Calculate prediction statistics.

The 100-record database sample was deliberately balanced, containing 50 fraudulent and 50 legitimate transactions.

Therefore, dashboard statistics from this sample should not be interpreted as real-world fraud prevalence.

### 12. Power BI Dashboard
The Power BI dashboard presents:
- Total transactions.
- Fraudulent transactions.
- Legitimate transactions.
- Sample fraud detection rate.
- Fraud versus legitimate distribution.
- Fraud probability analysis.
- Average transaction amount by prediction.
- High-risk transaction records.

### 13. Project Limitations
- The system uses a historical public dataset.
- The dataset contains anonymised features.
- Predictions are not guaranteed to be correct.
- The database contains a demonstration sample rather than live banking transactions.
- The system has not been tested in a real banking environment.
- Further validation and monitoring would be required before real-world deployment.

### 14. Future Scope
- Develop a real-time transaction analysis interface.
- Evaluate additional machine learning algorithms.
- Perform probability threshold tuning.
- Add automated risk alerts.
- Explore model monitoring and explainability.
- Integrate larger and more diverse datasets.

### 15. Conclusion
FraudShield demonstrates how data analysis, machine learning, SQL, and business intelligence tools can work together to analyse financial transaction risks.

The project provides practical experience in data preprocessing, model training, model evaluation, database integration, and dashboard development.

**Project Status:** Academic and portfolio prototype.
