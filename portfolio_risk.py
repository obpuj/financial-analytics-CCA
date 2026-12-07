import pandas as pd
import numpy as np

# --------------------------------------------------
# 1. Load historical returns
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

returns_matrix = returns_matrix[stocks]

# --------------------------------------------------
# 2. Load portfolio weights
# --------------------------------------------------

equal_weights = np.array(
    [0.20, 0.20, 0.20, 0.20, 0.20]
)

max_sharpe_weights = pd.read_csv(
    "data/processed/max_sharpe_weights.csv",
    index_col=0
).iloc[:, 0].values

min_vol_weights = pd.read_csv(
    "data/processed/min_volatility_weights.csv",
    index_col=0
).iloc[:, 0].values

# --------------------------------------------------
# 3. Daily portfolio returns
# --------------------------------------------------

portfolios = {
    "Equal Weight": returns_matrix.dot(equal_weights),
    "Maximum Sharpe": returns_matrix.dot(max_sharpe_weights),
    "Minimum Volatility": returns_matrix.dot(min_vol_weights)
}

# --------------------------------------------------
# 4. Historical VaR and CVaR
# --------------------------------------------------

confidence_level = 0.99
alpha = 1 - confidence_level

def calculate_var_cvar(returns):

    threshold = returns.quantile(alpha)

    # VaR and CVaR expressed as positive losses
    var = -threshold

    cvar = -returns[
        returns <= threshold
    ].mean()

    return var, cvar

# --------------------------------------------------
# 5. Historical 5-day returns
# --------------------------------------------------

def calculate_5day_returns(returns):

    five_day_returns = (
        (1 + returns)
        .rolling(window=5)
        .apply(np.prod, raw=True)
        - 1
    )

    return five_day_returns.dropna()

# --------------------------------------------------
# 6. Maximum Drawdown
# --------------------------------------------------

def calculate_max_drawdown(returns):

    cumulative_returns = (
        1 + returns
    ).cumprod()

    running_max = cumulative_returns.cummax()

    drawdown = (
        cumulative_returns / running_max
    ) - 1

    return drawdown.min()

# --------------------------------------------------
# 7. Risk calculations
# --------------------------------------------------

results = []

for name, portfolio_returns in portfolios.items():

    # Daily risk
    daily_var, daily_cvar = calculate_var_cvar(
        portfolio_returns
    )

    # Historical 5-day risk
    five_day_returns = calculate_5day_returns(
        portfolio_returns
    )

    five_day_var, five_day_cvar = calculate_var_cvar(
        five_day_returns
    )

    # Performance
    annual_return = (
        portfolio_returns.mean() * 252
    )

    annual_volatility = (
        portfolio_returns.std() * np.sqrt(252)
    )

    sharpe_ratio = (
        annual_return - 0.066
    ) / annual_volatility

    # Maximum drawdown
    max_drawdown = calculate_max_drawdown(
        portfolio_returns
    )

    results.append({
        "Portfolio": name,
        "Annual_Return": annual_return,
        "Annual_Volatility": annual_volatility,
        "Sharpe_Ratio": sharpe_ratio,
        "Daily_VaR_99": daily_var,
        "Daily_CVaR_99": daily_cvar,
        "5_Day_VaR_99": five_day_var,
        "5_Day_CVaR_99": five_day_cvar,
        "Maximum_Drawdown": max_drawdown
    })

# --------------------------------------------------
# 8. Display results
# --------------------------------------------------

risk_results = pd.DataFrame(results)

print("\nPORTFOLIO RISK ANALYTICS")
print("========================")

print(
    risk_results.to_string(
        index=False,
        float_format=lambda x: f"{x:.4f}"
    )
)

# --------------------------------------------------
# 9. Save results
# --------------------------------------------------

risk_results.to_csv(
    "data/processed/portfolio_risk_results.csv",
    index=False
)

print(
    "\nResults saved to "
    "data/processed/portfolio_risk_results.csv"
)