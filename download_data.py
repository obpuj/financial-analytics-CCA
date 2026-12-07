
import yfinance as yf
import pandas as pd
from pathlib import Path

# ==========================================
# FINANCIAL ANALYTICS CCA - ROLL NUMBER 36
# ==========================================

tickers = [
    "CIPLA.NS",
    "UPL.NS",
    "VEDL.NS",
    "BHARTIARTL.NS",
    "ONGC.NS",
    "^NSEI",
    "BTC-USD"
]

start_date = "2022-11-01"
end_date = "2025-11-01"  # Yahoo Finance end date is exclusive

output_path = Path("data/raw/all_prices.csv")

all_data = []

print("Downloading historical financial data...")
print("Period: 01-Nov-2022 to 31-Oct-2025")
print("-" * 50)

for ticker in tickers:

    print(f"Downloading {ticker}...")

    data = yf.download(
        ticker,
        start=start_date,
        end=end_date,
        interval="1d",
        auto_adjust=False,
        progress=False
    )

    if data.empty:
        print(f"WARNING: No data downloaded for {ticker}")
        continue

    # Handle Yahoo Finance MultiIndex columns
    if isinstance(data.columns, pd.MultiIndex):
        data.columns = data.columns.get_level_values(0)

    data = data.reset_index()

    # Keep the required fields
    required_columns = [
        "Date",
        "Open",
        "High",
        "Low",
        "Close",
        "Volume"
    ]

    data = data[required_columns]

    # Add ticker identifier
    data["Ticker"] = ticker

    all_data.append(data)

    print(f"Downloaded {len(data)} rows for {ticker}")

# Combine all instruments
if all_data:

    final_data = pd.concat(all_data, ignore_index=True)

    # Arrange columns
    final_data = final_data[
        ["Ticker", "Date", "Open", "High", "Low", "Close", "Volume"]
    ]

    # Save raw data
    output_path.parent.mkdir(parents=True, exist_ok=True)

    final_data.to_csv(output_path, index=False)

    print("\n" + "=" * 50)
    print("DOWNLOAD COMPLETED")
    print("=" * 50)

    print(f"\nFile saved at: {output_path}")
    print(f"Total rows: {len(final_data)}")
    print(f"Total instruments: {final_data['Ticker'].nunique()}")

    print("\nRows per instrument:")
    print(final_data.groupby("Ticker").size())

    print("\nDate range downloaded:")
    print("Minimum date:", final_data["Date"].min())
    print("Maximum date:", final_data["Date"].max())

    print("\nFirst 5 rows:")
    print(final_data.head())

else:
    print("ERROR: No data was downloaded.")
