
import pandas as pd

# Load dataset
df = pd.read_csv("datasets/creditcard.csv")

# Separate input features and target
X = df.drop("Class", axis=1)
y = df["Class"]

# Display dataset information
print("FEATURE DATA:")
print(X.shape)

print("\nTARGET DATA:")
print(y.shape)

print("\nCLASS DISTRIBUTION:")
print(y.value_counts())

print("\nDATA PREPARATION COMPLETED")

from sklearn.model_selection import train_test_split

# Split dataset into training and testing sets
X_train, X_test, y_train, y_test = train_test_split(
    X,
    y,
    test_size=0.20,
    random_state=42,
    stratify=y
)

print("\nTRAINING AND TESTING DATA:")
print("Training features:", X_train.shape)
print("Testing features:", X_test.shape)

print("\nFraud cases in training data:", sum(y_train))
print("Fraud cases in testing data:", sum(y_test))
from sklearn.pipeline import Pipeline
from sklearn.preprocessing import StandardScaler
from sklearn.linear_model import LogisticRegression

# Create Logistic Regression model
model = Pipeline([
    ("scaler", StandardScaler()),
    ("classifier", LogisticRegression(
        class_weight="balanced",
        max_iter=1000,
        random_state=42
    ))
])

# Train the model
print("\nTraining Logistic Regression model...")

model.fit(X_train, y_train)

print("MODEL TRAINING COMPLETED!")
from sklearn.metrics import (
    classification_report,
    confusion_matrix,
    precision_score,
    recall_score,
    f1_score
)

# Make predictions on test data
y_pred = model.predict(X_test)

# Display confusion matrix
print("\nCONFUSION MATRIX:")
print(confusion_matrix(y_test, y_pred))

# Display classification report
print("\nCLASSIFICATION REPORT:")
print(classification_report(y_test, y_pred))

# Display important metrics
print("\nMODEL PERFORMANCE:")
print("Precision:", precision_score(y_test, y_pred))
print("Recall:", recall_score(y_test, y_pred))
print("F1 Score:", f1_score(y_test, y_pred))
from sklearn.ensemble import RandomForestClassifier

# Create Random Forest model
rf_model = RandomForestClassifier(
    n_estimators=100,
    class_weight="balanced_subsample",
    random_state=42,
    n_jobs=-1
)

print("\nTraining Random Forest model...")

rf_model.fit(X_train, y_train)

print("RANDOM FOREST TRAINING COMPLETED!")

# Make predictions
rf_pred = rf_model.predict(X_test)

# Evaluate model
print("\nRANDOM FOREST CLASSIFICATION REPORT:")
print(classification_report(y_test, rf_pred))

print("\nRANDOM FOREST CONFUSION MATRIX:")
print(confusion_matrix(y_test, rf_pred))

print("\nRANDOM FOREST PERFORMANCE:")
print("Precision:", precision_score(y_test, rf_pred))
print("Recall:", recall_score(y_test, rf_pred))
print("F1 Score:", f1_score(y_test, rf_pred))
import joblib

# Save trained models
joblib.dump(rf_model, "models/fraud_detection_model.pkl")

joblib.dump(model, "models/logistic_regression_model.pkl")

print("\nMODELS SAVED SUCCESSFULLY!")
import matplotlib.pyplot as plt
import pandas as pd

# Extract feature importance
feature_importance = pd.DataFrame({
    "Feature": X.columns,
    "Importance": rf_model.feature_importances_
})

# Sort features by importance
feature_importance = feature_importance.sort_values(
    by="Importance",
    ascending=False
)

# Display top 10 features
print("\nTOP 10 IMPORTANT FEATURES:")
print(feature_importance.head(10))

# Create visualization
plt.figure(figsize=(10, 6))

plt.barh(
    feature_importance.head(10)["Feature"],
    feature_importance.head(10)["Importance"]
)

plt.gca().invert_yaxis()

plt.title("Top 10 Features - Fraud Detection Model")
plt.xlabel("Importance Score")
plt.ylabel("Transaction Features")

plt.tight_layout()

plt.savefig("screenshots/feature_importance.png", dpi=300)

plt.show()

print("\nFEATURE IMPORTANCE CHART SAVED!")