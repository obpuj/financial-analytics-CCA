
import pandas as pd
import numpy as np
from pathlib import Path

# ==========================================
# FINANCIAL ANALYTICS CCA - ROLL NUMBER 36
# DAILY RETURN CALCULATION
# ==========================================

input_path = Path("data/processed/clean_prices.csv")

output_path = Path("data/processed/returns.csv")

# Load cleaned price data
df = pd.read_csv(input_path)

df["Date"] = pd.to_datetime(df["Date"])

# Sort chronologically within each instrument
df = df.sort_values(
    ["Ticker", "Date"]
).reset_index(drop=True)

# ==========================================
# 1. CALCULATE SIMPLE RETURNS
# ==========================================

df["Previous_Close"] = (
    df.groupby("Ticker")["Close"].shift(1)
)

df["Simple_Return"] = (
    (df["Close"] - df["Previous_Close"])
    / df["Previous_Close"]
)

# ==========================================
# 2. CALCULATE LOG RETURNS
# ==========================================

df["Log_Return"] = np.log(
    df["Close"] / df["Previous_Close"]
)

# ==========================================
# 3. REMOVE FIRST OBSERVATION PER TICKER
# ==========================================

# First observation has no previous closing price
returns_df = df.dropna(
    subset=["Simple_Return", "Log_Return"]
).copy()

# ==========================================
# 4. VALIDATE RETURNS
# ==========================================

print("=" * 60)
print("RETURN CALCULATION RESULTS")
print("=" * 60)

print("Price dataset rows:", len(df))
print("Return dataset rows:", len(returns_df))

print("\nMissing values:")
print(returns_df[
    ["Simple_Return", "Log_Return"]
].isnull().sum())

print("\nReturns by instrument:")
print(returns_df.groupby("Ticker").size())

print("\nSimple return statistics:")
print(returns_df["Simple_Return"].describe())

print("\nLog return statistics:")
print(returns_df["Log_Return"].describe())

# ==========================================
# 5. SAVE RETURNS DATASET
# ==========================================

output_path.parent.mkdir(
    parents=True,
    exist_ok=True
)

returns_df.to_csv(
    output_path,
    index=False
)

print("\nReturns dataset saved to:")
print(output_path)

print("\nFirst 10 rows:")
print(
    returns_df[
        [
            "Ticker",
            "Date",
            "Close",
            "Previous_Close",
            "Simple_Return",
            "Log_Return"
        ]
    ].head(10)
)

print("\nRETURN CALCULATION COMPLETED")
