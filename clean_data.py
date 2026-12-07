
import pandas as pd
from pathlib import Path

# ==========================================
# FINANCIAL ANALYTICS CCA - ROLL NUMBER 36
# DATA CLEANING AND VALIDATION
# ==========================================

input_path = Path("data/raw/all_prices.csv")
output_path = Path("data/processed/clean_prices.csv")
summary_path = Path("data/processed/cleaning_summary.csv")

# Load raw dataset
df = pd.read_csv(input_path)

print("=" * 60)
print("INITIAL DATASET")
print("=" * 60)

print("Rows:", len(df))
print("Columns:", df.columns.tolist())
print("\nMissing values:")
print(df.isnull().sum())

initial_rows = len(df)

# ==========================================
# 1. STANDARDIZE COLUMN NAMES
# ==========================================

df.columns = df.columns.str.strip()

# ==========================================
# 2. CONVERT DATA TYPES
# ==========================================

df["Date"] = pd.to_datetime(df["Date"], errors="coerce")

numeric_columns = [
    "Open",
    "High",
    "Low",
    "Close",
    "Volume"
]

for column in numeric_columns:
    df[column] = pd.to_numeric(df[column], errors="coerce")

# ==========================================
# 3. REMOVE ROWS WITH INVALID ESSENTIAL DATA
# ==========================================

# Ticker and Date are essential
df = df.dropna(subset=["Ticker", "Date"])

# OHLC prices are essential for price analysis
df = df.dropna(subset=["Open", "High", "Low", "Close"])

rows_after_missing = len(df)

# ==========================================
# 4. REMOVE INVALID PRICE RECORDS
# ==========================================

# Prices must be positive
df = df[
    (df["Open"] > 0) &
    (df["High"] > 0) &
    (df["Low"] > 0) &
    (df["Close"] > 0)
]

rows_after_invalid_prices = len(df)

# ==========================================
# 5. VALIDATE OHLC RELATIONSHIPS
# ==========================================

# High must be greater than or equal to
# Open, Close and Low

valid_ohlc = (
    (df["High"] >= df["Open"]) &
    (df["High"] >= df["Close"]) &
    (df["High"] >= df["Low"]) &
    (df["Low"] <= df["Open"]) &
    (df["Low"] <= df["Close"])
)

df = df[valid_ohlc]

rows_after_ohlc = len(df)

# ==========================================
# 6. VALIDATE VOLUME
# ==========================================

# Negative volume is invalid
df.loc[df["Volume"] < 0, "Volume"] = pd.NA

# Missing volume is retained rather than
# inventing a value

# ==========================================
# 7. REMOVE DUPLICATES
# ==========================================

duplicates = df.duplicated(
    subset=["Ticker", "Date"],
    keep="first"
).sum()

df = df.drop_duplicates(
    subset=["Ticker", "Date"],
    keep="first"
)

rows_after_duplicates = len(df)

# ==========================================
# 8. SORT DATA
# ==========================================

df = df.sort_values(
    by=["Ticker", "Date"]
).reset_index(drop=True)

# ==========================================
# 9. FINAL VALIDATION
# ==========================================

print("\n" + "=" * 60)
print("CLEANING RESULTS")
print("=" * 60)

print("Initial rows:", initial_rows)
print("After missing essential values:", rows_after_missing)
print("After invalid prices:", rows_after_invalid_prices)
print("After OHLC validation:", rows_after_ohlc)
print("Duplicate records removed:", duplicates)
print("Final rows:", len(df))

print("\nMissing values after cleaning:")
print(df.isnull().sum())

print("\nRows per ticker:")
print(df.groupby("Ticker").size())

print("\nDate range:")
print("Start:", df["Date"].min())
print("End:", df["Date"].max())

# ==========================================
# 10. SAVE CLEAN DATASET
# ==========================================

output_path.parent.mkdir(parents=True, exist_ok=True)

df.to_csv(output_path, index=False)

# ==========================================
# 11. CREATE CLEANING SUMMARY
# ==========================================

summary = pd.DataFrame({
    "Metric": [
        "Initial rows",
        "Rows after removing missing essential values",
        "Rows after invalid price filtering",
        "Rows after OHLC validation",
        "Duplicate records removed",
        "Final cleaned rows",
        "Rows removed overall"
    ],
    "Value": [
        initial_rows,
        rows_after_missing,
        rows_after_invalid_prices,
        rows_after_ohlc,
        duplicates,
        len(df),
        initial_rows - len(df)
    ]
})

summary.to_csv(summary_path, index=False)

print("\nCleaned dataset saved to:")
print(output_path)

print("\nCleaning summary saved to:")
print(summary_path)

print("\nFirst 5 cleaned rows:")
print(df.head())

print("\nDATA CLEANING COMPLETED")
