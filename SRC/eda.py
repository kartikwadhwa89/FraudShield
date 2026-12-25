import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
import numpy as np

# Load dataset
df = pd.read_csv("datasets/creditcard.csv")

# Display dataset information
print("DATASET SHAPE:")
print(df.shape)

print("\nFIRST 5 TRANSACTIONS:")
print(df.head())

print("\nDATASET INFORMATION:")
print(df.info())

print("\nMISSING VALUES:")
print(df.isnull().sum().sum())
print("\nTRANSACTION AMOUNT ANALYSIS:")

print(df["Amount"].describe())

print("\nAVERAGE TRANSACTION AMOUNT:")

print(df.groupby("Class")["Amount"].mean())

print("\nMEDIAN TRANSACTION AMOUNT:")

print(df.groupby("Class")["Amount"].median())
# Fraud vs Legitimate Transaction Amounts

plt.figure(figsize=(10, 6))

sns.boxplot(
    x="Class",
    y="Amount",
    data=df
)

plt.title("Transaction Amount Distribution: Fraud vs Legitimate")
plt.xlabel("Transaction Class (0 = Legitimate, 1 = Fraud)")
plt.ylabel("Transaction Amount")

plt.savefig(
    "screenshots/amount_distribution.png",
    dpi=300
)

plt.show()
# Log-transformed Transaction Amount Analysis

df["Log_Amount"] = np.log1p(df["Amount"])

plt.figure(figsize=(10, 6))

sns.boxplot(
    x="Class",
    y="Log_Amount",
    data=df
)

plt.title("FraudShield | Log-Transformed Transaction Amounts")
plt.xlabel("Transaction Class (0 = Legitimate, 1 = Fraud)")
plt.ylabel("Log(1 + Transaction Amount)")

plt.tight_layout()

plt.savefig(
    "screenshots/amount_distribution_log.png",
    dpi=300
)

plt.show()
# Feature Analysis

print("\nFEATURE ANALYSIS:")

feature_means = df.groupby("Class").mean(numeric_only=True)

fraud_difference = (
    feature_means.loc[1, "V1":"V28"]
    - feature_means.loc[0, "V1":"V28"]
)

feature_difference = fraud_difference.abs().sort_values(
    ascending=False
)

print("\nTOP 10 FEATURES WITH LARGEST MEAN DIFFERENCE:")
print(feature_difference.head(10))
# Top 10 Feature Differences Visualization

plt.figure(figsize=(10, 6))

feature_difference.head(10).sort_values().plot(
    kind="barh"
)

plt.title("FraudShield | Top 10 Features by Mean Difference")
plt.xlabel("Absolute Difference in Mean Values")
plt.ylabel("Features")

plt.tight_layout()

plt.savefig(
    "screenshots/top_10_feature_differences.png",
    dpi=300
)

plt.show()