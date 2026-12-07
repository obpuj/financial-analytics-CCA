import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

# Load returns
df = pd.read_csv("data/processed/returns.csv")

# Pivot data to create a return matrix
returns_matrix = df.pivot(
    index="Date",
    columns="Ticker",
    values="Simple_Return"
)

# Calculate correlation matrix
correlation_matrix = returns_matrix.corr()

# Save correlation matrix
correlation_matrix.to_csv(
    "data/processed/correlation_matrix.csv"
)

# Display matrix
print("\nCORRELATION MATRIX")
print(correlation_matrix.round(4))

# Generate heatmap
plt.figure(figsize=(12, 9))

sns.heatmap(
    correlation_matrix,
    annot=True,
    cmap="coolwarm",
    fmt=".2f",
    linewidths=0.5,
    vmin=-1,
    vmax=1,
    center=0
)

plt.title("Daily Return Correlation Matrix")
plt.tight_layout()

plt.savefig(
    "data/processed/correlation_heatmap.png",
    dpi=300
)

plt.show()

print("\nCorrelation matrix and heatmap saved.")