import pandas as pd
import numpy as np

# Load returns data
returns = pd.read_csv("data/processed/returns.csv")

# Select the five assigned stocks
stocks = [
    "BHARTIARTL.NS",
    "CIPLA.NS",
    "ONGC.NS",
    "UPL.NS",
    "VEDL.NS"
]

# Filter stock returns
stock_returns = returns[
    returns["Ticker"].isin(stocks)
]

# Create returns matrix
returns_matrix = stock_returns.pivot(
    index="Date",
    columns="Ticker",
    values="Simple_Return"
)

# Remove dates with missing values
returns_matrix = returns_matrix.dropna()

# Equal-weighted portfolio
weights = np.array([0.20, 0.20, 0.20, 0.20, 0.20])

# Daily portfolio returns
portfolio_returns = returns_matrix.dot(weights)

# Annualized calculations
trading_days = 252
risk_free_rate = 0.066

annual_return = portfolio_returns.mean() * trading_days

annual_volatility = (
    portfolio_returns.std() * np.sqrt(trading_days)
)

sharpe_ratio = (
    annual_return - risk_free_rate
) / annual_volatility

# Portfolio risk
covariance_matrix = returns_matrix.cov() * trading_days

portfolio_variance = (
    weights.T @ covariance_matrix.values @ weights
)

portfolio_volatility = np.sqrt(portfolio_variance)

# Portfolio results
print("\nPORTFOLIO ANALYTICS")
print("-------------------")

print(f"Annualized Return: {annual_return:.4%}")
print(f"Annualized Volatility: {annual_volatility:.4%}")
print(f"Sharpe Ratio: {sharpe_ratio:.4f}")
print(f"Portfolio Variance: {portfolio_variance:.6f}")
print(f"Portfolio Volatility: {portfolio_volatility:.4%}")

# Individual stock weights
weight_table = pd.DataFrame({
    "Ticker": stocks,
    "Weight": weights
})

print("\nPORTFOLIO WEIGHTS")
print(weight_table)

# Save results
portfolio_returns.to_csv(
    "data/processed/portfolio_returns.csv"
)

covariance_matrix.to_csv(
    "data/processed/covariance_matrix.csv"
)

weight_table.to_csv(
    "data/processed/portfolio_weights.csv",
    index=False
)

print("\nFiles saved successfully.")