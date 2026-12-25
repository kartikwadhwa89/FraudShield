# FraudShield

FraudShield is a portfolio project that explores credit-card fraud detection with Python, compares two classification models, stores a small prediction sample in MySQL, and presents analysis in Power BI.

It is an academic demonstration—not a live fraud-monitoring service or a production banking system.

## What the project does

- Explores an anonymised credit-card transaction dataset.
- Trains Logistic Regression and Random Forest classifiers.
- Compares precision, recall, and F1-score on a stratified hold-out test set.
- Saves the trained models with Joblib.
- Scores a sample of held-out transactions and stores selected fields in MySQL.
- Uses SQL queries and a Power BI report to examine the sample.

## Tools

Python, pandas, NumPy, scikit-learn, Matplotlib, Seaborn, Joblib, MySQL, PyMySQL, python-dotenv, SQL, and Power BI.

## Repository layout

```text
FraudShield/
├── SRC/
│   ├── model_training.py
│   ├── predict_transaction.py
│   ├── model_comparison.py
│   ├── confusion_matrix.py
│   ├── database_connection.py
│   └── store_predictions.py
├── SQL/
│   ├── fraudshield_schema.sql
│   └── fraudshield_analysis.sql
├── models/
│   ├── fraud_detection_model.pkl
│   └── logistic_regression_model.pkl
├── dashboard/
│   ├── FraudShield_Dashboard.pbix
│   └── FraudShield_Dashboard.pdf
├── screenshots/
├── documentation/
├── datasets/                 # Create locally; dataset is not committed
├── check_dataset.py
├── requirements.txt
└── README.md
```

## Dataset setup

The training scripts expect the public **Credit Card Fraud Detection** dataset from the Machine Learning Group at Université Libre de Bruxelles.

1. Obtain the dataset from its original public distribution or the linked Kaggle dataset: https://www.kaggle.com/datasets/mlg-ulb/creditcardfraud
2. Create a folder named `datasets` in the repository root.
3. Place the CSV file at `datasets/creditcard.csv`.

The CSV is intentionally not stored in this repository. It is large and is excluded by `.gitignore`. The data contains 284,807 transactions, including 492 fraud cases.

## Local setup

Use Python 3.10 or newer.

```bash
git clone https://github.com/kartikwadhwa89/FraudShield.git
cd FraudShield

python -m venv .venv
```

Activate the environment:

```powershell
# Windows PowerShell
.venv\Scripts\Activate.ps1
```

```bash
# macOS / Linux
source .venv/bin/activate
```

Install dependencies:

```bash
python -m pip install --upgrade pip
pip install -r requirements.txt
```

Run the dataset check and train the models from the repository root:

```bash
python check_dataset.py
python SRC/model_training.py
```

The training script writes model files to `models/` and the feature-importance plot to `screenshots/`. Those folders are included in the repository. Run scripts from the repository root so their relative paths resolve correctly.

To score one held-out example:

```bash
python SRC/predict_transaction.py
```

## Model results

The results recorded for the current evaluated test split are:

| Metric | Logistic Regression | Random Forest |
|---|---:|---:|
| Precision | 6.10% | 96.00% |
| Recall | 91.84% | 73.47% |
| F1-score | 11.44% | 83.24% |

Random Forest has the higher F1-score in this evaluation, while Logistic Regression has higher recall. The choice of model depends on the cost of missed fraud versus false alerts. These figures describe this particular split and setup; they are not a guarantee of future performance.

## MySQL setup

1. Install and start MySQL.
2. Run `SQL/fraudshield_schema.sql` in MySQL Workbench or the MySQL client.
3. Create a local `.env` file in the repository root with your database password:

```dotenv
DB_PASSWORD=your_local_mysql_password
```

Do not commit your real `.env` file or credentials.

Then run:

```bash
python SRC/database_connection.py
python SRC/store_predictions.py
```

The storage script inserts a demonstration sample of 100 held-out records: 50 legitimate and 50 fraudulent. This is a deliberately balanced sample, not a representation of real-world fraud prevalence. The SQL analysis queries in `SQL/fraudshield_analysis.sql` operate on this sample.

## Power BI

Open `dashboard/FraudShield_Dashboard.pbix` in Power BI Desktop. A PDF export is also included for a quick preview. Dashboard figures based on the MySQL sample should be interpreted as sample-level analysis.

## Limitations

- Uses a historical, anonymised dataset rather than live bank transactions.
- The model's results depend on the dataset, split, and chosen classification threshold.
- The database stores a small demonstration sample.
- No real-time ingestion, alerting, production monitoring, or banking integration is implemented.
- This project is for learning and portfolio demonstration only.

## Project documentation

See [PROJECT_DOCUMENTATION.md](documentation/PROJECT_DOCUMENTATION.md) for the longer project write-up.

## Author

Kartik Wadhwa
