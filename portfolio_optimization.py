import pandas as pd
import numpy as np
import matplotlib.pyplot as plt

# --------------------------------------------------
# 1. Load data
# --------------------------------------------------

returns = pd.read_csv("data/processed/returns.csv")

stocks = [
    "BHARTIARTL.NS",
    "CIPLA.NS",
    "ONGC.NS",
    "UPL.NS",
    "VEDL.NS"
]

stock_returns = returns[
    returns["Ticker"].isin(stocks)
]

returns_matrix = stock_returns.pivot(
    index="Date",
    columns="Ticker",
    values="Simple_Return"
).dropna()

# Ensure order is consistent
returns_matrix = returns_matrix[stocks]

# --------------------------------------------------
# 2. Calculate annualized parameters
# --------------------------------------------------

trading_days = 252
risk_free_rate = 0.066

mean_returns = returns_matrix.mean() * trading_days
cov_matrix = returns_matrix.cov() * trading_days

# --------------------------------------------------
# 3. Portfolio simulation
# --------------------------------------------------

num_portfolios = 100000

results = []
portfolio_weights = []

for _ in range(num_portfolios):

    weights = np.random.random(len(stocks))
    weights = weights / np.sum(weights)

    # Maximum individual stock weight constraint
    if np.any(weights > 0.35):
        continue

    portfolio_return = np.dot(
        weights, mean_returns.values
    )

    portfolio_variance = np.dot(
        weights.T,
        np.dot(cov_matrix.values, weights)
    )

    portfolio_volatility = np.sqrt(
        portfolio_variance
    )

    sharpe_ratio = (
        portfolio_return - risk_free_rate
    ) / portfolio_volatility

    results.append([
        portfolio_return,
        portfolio_volatility,
        sharpe_ratio
    ])

    portfolio_weights.append(weights)

# --------------------------------------------------
# 4. Create results DataFrame
# --------------------------------------------------

results_df = pd.DataFrame(
    results,
    columns=[
        "Annual_Return",
        "Annual_Volatility",
        "Sharpe_Ratio"
    ]
)

weights_df = pd.DataFrame(
    portfolio_weights,
    columns=stocks
)

# --------------------------------------------------
# 5. Identify optimal portfolios
# --------------------------------------------------

max_sharpe_index = results_df[
    "Sharpe_Ratio"
].idxmax()

min_volatility_index = results_df[
    "Annual_Volatility"
].idxmin()

max_sharpe_portfolio = results_df.loc[
    max_sharpe_index
]

min_volatility_portfolio = results_df.loc[
    min_volatility_index
]

max_sharpe_weights = weights_df.loc[
    max_sharpe_index
]

min_volatility_weights = weights_df.loc[
    min_volatility_index
]

# --------------------------------------------------
# 6. Display results
# --------------------------------------------------

print("\nMAXIMUM SHARPE PORTFOLIO")
print("------------------------")

print(max_sharpe_portfolio)
print("\nWeights:")
print(max_sharpe_weights)

print("\nMINIMUM VOLATILITY PORTFOLIO")
print("---------------------------")

print(min_volatility_portfolio)
print("\nWeights:")
print(min_volatility_weights)

# --------------------------------------------------
# 7. Save results
# --------------------------------------------------

results_df.to_csv(
    "data/processed/optimization_results.csv",
    index=False
)

max_sharpe_weights.to_csv(
    "data/processed/max_sharpe_weights.csv"
)

min_volatility_weights.to_csv(
    "data/processed/min_volatility_weights.csv"
)

# --------------------------------------------------
# 8. Efficient Frontier Visualization
# --------------------------------------------------

plt.figure(figsize=(12, 8))

scatter = plt.scatter(
    results_df["Annual_Volatility"],
    results_df["Annual_Return"],
    c=results_df["Sharpe_Ratio"],
    cmap="viridis",
    alpha=0.5
)

plt.colorbar(
    scatter,
    label="Sharpe Ratio"
)

# Maximum Sharpe portfolio
plt.scatter(
    max_sharpe_portfolio["Annual_Volatility"],
    max_sharpe_portfolio["Annual_Return"],
    marker="*",
    s=300,
    label="Maximum Sharpe Portfolio"
)

# Minimum volatility portfolio
plt.scatter(
    min_volatility_portfolio["Annual_Volatility"],
    min_volatility_portfolio["Annual_Return"],
    marker="X",
    s=200,
    label="Minimum Volatility Portfolio"
)

plt.xlabel("Annualized Volatility")
plt.ylabel("Annualized Return")

plt.title("Efficient Frontier - Five Stock Portfolio")

plt.legend()
plt.grid(True)

plt.savefig(
    "data/processed/efficient_frontier.png",
    dpi=300,
    bbox_inches="tight"
)

plt.show()

print("\nOptimization completed successfully.")