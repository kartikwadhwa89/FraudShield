import pandas as pd
import joblib
from sklearn.model_selection import train_test_split

# Load saved model
model = joblib.load("models/fraud_detection_model.pkl")

# Load dataset
df = pd.read_csv("datasets/creditcard.csv")

# Separate features and target
X = df.drop("Class", axis=1)
y = df["Class"]

# Recreate the same test split
X_train, X_test, y_train, y_test = train_test_split(
    X,
    y,
    test_size=0.20,
    random_state=42,
    stratify=y
)

# Select one unseen test transaction
# Select an actual fraudulent transaction
fraud_index = y_test[y_test == 1].index[0]

transaction = X.loc[[fraud_index]]

# Predict transaction
prediction = model.predict(transaction)[0]

# Get fraud probability
probability = model.predict_proba(transaction)[0][1]

print("\n===== FRAUDSHIELD TRANSACTION ANALYSIS =====")

if prediction == 1:
    print("RESULT: POTENTIAL FRAUD")
else:
    print("RESULT: LIKELY LEGITIMATE")

print("Fraud Probability:", round(probability * 100, 2), "%")

print("Actual Result: Fraud")

print("\nANALYSIS COMPLETED!")