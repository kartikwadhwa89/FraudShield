import matplotlib.pyplot as plt
import numpy as np

# Model performance results
models = ["Logistic Regression", "Random Forest"]

precision = [0.061, 0.96]
recall = [0.9184, 0.7347]
f1_score = [0.1144, 0.8324]

# Set chart positions
x = np.arange(len(models))
width = 0.23

# Create chart
plt.figure(figsize=(10, 6))

plt.bar(x - width, precision, width, label="Precision")
plt.bar(x, recall, width, label="Recall")
plt.bar(x + width, f1_score, width, label="F1 Score")

# Formatting
plt.title("FraudShield - Model Performance Comparison")
plt.xlabel("Machine Learning Models")
plt.ylabel("Score")
plt.xticks(x, models)
plt.ylim(0, 1.1)

plt.legend()
plt.grid(axis="y", alpha=0.3)

plt.tight_layout()

# Save chart
plt.savefig(
    "screenshots/model_comparison.png",
    dpi=300
)

plt.show()

print("MODEL COMPARISON CHART SAVED SUCCESSFULLY!")
