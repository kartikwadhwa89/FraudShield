
import pandas as pd
import pymysql
import joblib
import os
from dotenv import load_dotenv

load_dotenv()

from sklearn.model_selection import train_test_split

# Load dataset
df = pd.read_csv("datasets/creditcard.csv")

X = df.drop("Class", axis=1)
y = df["Class"]

# Recreate the same test dataset
_, X_test, _, y_test = train_test_split(
    X, y,
    test_size=0.2,
    random_state=42,
    stratify=y
)

# Load trained Random Forest model
model = joblib.load("models/fraud_detection_model.pkl")

# Select 50 legitimate and 50 fraud transactions
legitimate_indices = y_test[y_test == 0].index[:50]
fraud_indices = y_test[y_test == 1].index[:50]

selected_indices = legitimate_indices.union(fraud_indices)

transactions = X.loc[selected_indices]
actual_results = y.loc[selected_indices]

# Generate predictions
probabilities = model.predict_proba(transactions)[:, 1]
predictions = model.predict(transactions)

# Connect to MySQL
connection = pymysql.connect(
    host="localhost",
    user="root",
    password=os.getenv("DB_PASSWORD"),
    database="fraudshield",
    port=3306
)

# Prepare records
records = []

for i, index in enumerate(selected_indices):
    records.append((
        float(transactions.loc[index, "Time"]),
        float(transactions.loc[index, "Amount"]),
        float(probabilities[i]),
        "Fraud" if predictions[i] == 1 else "Legitimate",
        "Fraud" if actual_results.loc[index] == 1 else "Legitimate"
    ))

# Insert records into database
with connection.cursor() as cursor:
    sql = """
    INSERT INTO transactions
    (transaction_time, amount, fraud_probability,
     predicted_result, actual_result)
    VALUES (%s, %s, %s, %s, %s)
    """

    cursor.executemany(sql, records)

connection.commit()
connection.close()

print("Successfully stored", len(records), "transactions in MySQL!")
