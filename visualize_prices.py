import pandas as pd
import matplotlib.pyplot as plt
import os

# Load cleaned historical prices
df = pd.read_csv("data/processed/clean_prices.csv")

df["Date"] = pd.to_datetime(df["Date"])

# Create output directory
os.makedirs("outputs/charts", exist_ok=True)

# Plot each instrument separately
for ticker in df["Ticker"].unique():

    data = df[df["Ticker"] == ticker].sort_values("Date")

    plt.figure(figsize=(12, 6))

    plt.plot(data["Date"], data["Close"], linewidth=1.5)

    plt.title(f"Historical Closing Price - {ticker}")
    plt.xlabel("Date")
    plt.ylabel("Closing Price")
    plt.grid(True, alpha=0.3)

    plt.tight_layout()

    filename = ticker.replace("^", "").replace(".", "_")

    plt.savefig(
        f"outputs/charts/{filename}_price_trend.png",
        dpi=300
    )

    plt.show()

    plt.close()

print("All price trend charts generated successfully.")