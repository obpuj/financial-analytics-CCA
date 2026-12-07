import pandas as pd

# Load calculated returns
df = pd.read_csv("data/processed/returns.csv")

# Calculate statistics for each instrument
stats = df.groupby("Ticker")["Simple_Return"].agg([
    "mean",
    "median",
    "std",
    "var",
    "min",
    "max",
    "skew",
    "kurt"
])

# Convert daily returns to percentages for easier interpretation
stats["mean"] *= 100
stats["median"] *= 100
stats["std"] *= 100
stats["min"] *= 100
stats["max"] *= 100

# Save results
stats.to_csv("data/processed/descriptive_statistics.csv")

# Display results
print("\nDESCRIPTIVE STATISTICS")
print(stats.round(4))

print("\nStatistics saved to descriptive_statistics.csv")