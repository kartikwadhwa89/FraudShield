import pandas as pd
import matplotlib.pyplot as plt

df = pd.read_csv("datasets/creditcard.csv")

counts = df["Class"].value_counts()
percentages = df["Class"].value_counts(normalize=True) * 100

fig, ax = plt.subplots(figsize=(9, 6))

bars = ax.bar(
    ["Legitimate", "Fraudulent"],
    [counts[0], counts[1]]
)

ax.set_title("FraudShield | Transaction Analysis",
             fontsize=16, fontweight="bold")

ax.set_ylabel("Number of Transactions")
ax.set_xlabel("Transaction Type")

for bar, count, percentage in zip(
    bars, [counts[0], counts[1]],
    [percentages[0], percentages[1]]
):
    ax.text(
        bar.get_x() + bar.get_width() / 2,
        bar.get_height(),
        f"{count:,}\n({percentage:.3f}%)",
        ha="center",
        va="bottom"
    )

plt.tight_layout()

plt.savefig(
    "screenshots/fraud_distribution_professional.png",
    dpi=300
)

plt.show()