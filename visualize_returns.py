import pandas as pd
import matplotlib.pyplot as plt
import os

df = pd.read_csv("data/processed/returns.csv")

os.makedirs("outputs/charts", exist_ok=True)

for ticker in df["Ticker"].unique():

    data = df[df["Ticker"] == ticker]

    plt.figure(figsize=(10, 6))

    plt.hist(
        data["Simple_Return"],
        bins=50,
        edgecolor="black",
        alpha=0.7
    )

    plt.axvline(
        data["Simple_Return"].mean(),
        linestyle="--",
        label="Mean Return"
    )

    plt.axvline(
        data["Simple_Return"].median(),
        linestyle=":",
        label="Median Return"
    )

    plt.title(f"Daily Return Distribution - {ticker}")
    plt.xlabel("Daily Simple Return")
    plt.ylabel("Frequency")
    plt.legend()
    plt.grid(alpha=0.3)

    plt.tight_layout()

    filename = ticker.replace("^", "").replace(".", "_")

    plt.savefig(
        f"outputs/charts/{filename}_return_distribution.png",
        dpi=300
    )

    plt.show()
    plt.close()

print("All return distribution charts generated successfully.")