import pandas as pd
import matplotlib.pyplot as plt
import os

# Assigned parameters
PD = 0.02
LGD = 0.45
EAD = 500000

# Stress scenario
STRESS_PD = PD * 3

# Calculate Expected Loss
baseline_el = PD * LGD * EAD
stress_el = STRESS_PD * LGD * EAD

# Scenario analysis
results = pd.DataFrame({
    "Scenario": ["Baseline", "Stress"],
    "Probability of Default (PD)": [PD, STRESS_PD],
    "Loss Given Default (LGD)": [LGD, LGD],
    "Exposure at Default (EAD)": [EAD, EAD],
    "Expected Loss (₹)": [baseline_el, stress_el]
})

# Display results
print("\nCREDIT RISK ANALYSIS")
print("=" * 60)
print(results.to_string(index=False))

print(f"\nBaseline Expected Loss: ₹{baseline_el:,.2f}")
print(f"Stress Expected Loss: ₹{stress_el:,.2f}")
print(f"Increase in Expected Loss: ₹{stress_el - baseline_el:,.2f}")
print(f"Percentage Increase: {(stress_el / baseline_el - 1) * 100:.2f}%")

# Save results
output_dir = "data/processed"
os.makedirs(output_dir, exist_ok=True)

results.to_csv(
    os.path.join(output_dir, "credit_risk_analysis.csv"),
    index=False
)

# Visualization
plt.figure(figsize=(8, 5))

plt.bar(
    results["Scenario"],
    results["Expected Loss (₹)"]
)

plt.title("Credit Risk: Expected Loss Under Baseline and Stress Scenarios")
plt.xlabel("Scenario")
plt.ylabel("Expected Loss (₹)")
plt.grid(axis="y", alpha=0.3)

plt.tight_layout()

plt.savefig(
    "data/processed/credit_risk_comparison.png",
    dpi=300
)

plt.show()