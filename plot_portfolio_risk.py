import pandas as pd
import matplotlib.pyplot as plt
import os

df = pd.read_csv("data/processed/portfolio_risk_results.csv")

os.makedirs("reports/figures", exist_ok=True)

# 1. Annual Return vs Annual Volatility
plt.figure(figsize=(10, 6))

plt.scatter(
    df["Annual_Volatility"] * 100,
    df["Annual_Return"] * 100,
    s=150
)

for _, row in df.iterrows():
    plt.annotate(
        row["Portfolio"],
        (row["Annual_Volatility"] * 100,
         row["Annual_Return"] * 100),
        xytext=(8, 8),
        textcoords="offset points"
    )

plt.xlabel("Annualized Volatility (%)")
plt.ylabel("Annualized Return (%)")
plt.title("Portfolio Risk-Return Comparison")
plt.grid(True, alpha=0.3)
plt.tight_layout()

plt.savefig("reports/figures/portfolio_risk_return.png", dpi=300)
plt.show()


# 2. VaR and CVaR comparison
risk_metrics = [
    "Daily_VaR_99",
    "Daily_CVaR_99",
    "5_Day_VaR_99",
    "5_Day_CVaR_99"
]

plot_df = df.set_index("Portfolio")[risk_metrics] * 100

plot_df.plot(kind="bar", figsize=(12, 7))

plt.ylabel("Estimated Loss (%)")
plt.title("Portfolio VaR and CVaR Comparison (99% Confidence)")
plt.xticks(rotation=0)
plt.grid(axis="y", alpha=0.3)
plt.legend(title="Risk Metric")
plt.tight_layout()

plt.savefig("reports/figures/portfolio_var_cvar_comparison.png", dpi=300)
plt.show()


# 3. Maximum Drawdown comparison
plt.figure(figsize=(9, 6))

plt.bar(
    df["Portfolio"],
    df["Maximum_Drawdown"] * 100
)

plt.ylabel("Maximum Drawdown (%)")
plt.title("Maximum Drawdown Comparison")
plt.xticks(rotation=0)
plt.grid(axis="y", alpha=0.3)
plt.tight_layout()

plt.savefig("reports/figures/maximum_drawdown_comparison.png", dpi=300)
plt.show()

print("Portfolio risk charts generated successfully.")