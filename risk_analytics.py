import pandas as pd
import numpy as np

# Load returns
df = pd.read_csv("data/processed/returns.csv")

# Risk parameters
RISK_FREE_RATE = 0.066
CONFIDENCE_LEVEL = 0.99
HOLDING_PERIOD = 5

results = []

for ticker, group in df.groupby("Ticker"):

    returns = group["Simple_Return"].dropna()

    # Determine annualization factor
    if ticker == "BTC-USD":
        trading_days = 365
    else:
        trading_days = 252

    # Daily statistics
    daily_mean = returns.mean()
    daily_std = returns.std()

    # Annualized statistics
    annualized_return = daily_mean * trading_days
    annualized_volatility = daily_std * np.sqrt(trading_days)

    # Sharpe Ratio
    sharpe_ratio = (
        (annualized_return - RISK_FREE_RATE)
        / annualized_volatility
    )

    # Historical VaR
    daily_var = returns.quantile(1 - CONFIDENCE_LEVEL)

    # Historical CVaR
    daily_cvar = returns[
        returns <= daily_var
    ].mean()

    # 5-day VaR using square-root-of-time scaling
    var_5day = daily_var * np.sqrt(HOLDING_PERIOD)

    # 5-day CVaR using square-root-of-time scaling
    cvar_5day = daily_cvar * np.sqrt(HOLDING_PERIOD)

    results.append({
        "Ticker": ticker,
        "Annualized_Return": annualized_return,
        "Annualized_Volatility": annualized_volatility,
        "Sharpe_Ratio": sharpe_ratio,
        "Daily_VaR_99": daily_var,
        "Daily_CVaR_99": daily_cvar,
        "5_Day_VaR_99": var_5day,
        "5_Day_CVaR_99": cvar_5day
    })

# Create results dataframe
risk_df = pd.DataFrame(results)

# Convert return and risk values into percentages
percentage_columns = [
    "Annualized_Return",
    "Annualized_Volatility",
    "Daily_VaR_99",
    "Daily_CVaR_99",
    "5_Day_VaR_99",
    "5_Day_CVaR_99"
]

risk_df[percentage_columns] *= 100

# Save results
risk_df.to_csv(
    "data/processed/risk_analytics.csv",
    index=False
)

# Display results
print("\nRISK ANALYTICS")
print(risk_df.round(4).to_string(index=False))

print("\nSaved to risk_analytics.csv")