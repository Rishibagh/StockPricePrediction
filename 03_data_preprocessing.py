import pandas as pd
import numpy as np
import os

# --- Configuration ---
STOCK_PRICES_PATH = 'data/stock_prices.csv'
FAMA_FRENCH_PATH = 'data/F-F_Research_Data_Factors.CSV'
OUTPUT_PATH = 'data/preprocessed_data.csv'

# --- Data Loading ---


def load_data(stock_path, ff_path):
    """
    Loads the stock prices and Fama-French factor data from CSV files.
    """
    if not os.path.exists(stock_path) or not os.path.exists(ff_path):
        print("Error: Data files not found. Please run the acquisition scripts first.")
        return None, None

    stock_prices = pd.read_csv(stock_path, index_col='Date', parse_dates=True)

    # The Fama-French CSV file has metadata at the top. We need to skip the first 3 rows.
    # It also has metadata at the bottom, so we'll read until we find the copyright notice.
    with open(ff_path, 'r') as f:
        lines = f.readlines()

    # Find the line where the annual data starts or the copyright notice
    end_line = next((i for i, line in enumerate(lines)
                    if 'Copyright' in line), len(lines))

    # Read the data, skipping initial metadata and footer
    fama_french = pd.read_csv(
        ff_path, skiprows=3, nrows=end_line - 4, index_col=0)
    fama_french.index = pd.to_datetime(
        fama_french.index, format='%Y%m').to_period('M')
    fama_french = fama_french / 100  # Convert from percentage to decimal
    fama_french.rename(columns={'Mkt-RF': 'MKT_RF'}, inplace=True)

    print("Data loaded successfully.")
    return stock_prices, fama_french

# --- Data Processing ---


def preprocess_data(stock_prices, fama_french):
    """
    Preprocesses the data by calculating monthly returns and merging the datasets.
    """
    # 1. Calculate monthly returns from daily stock prices
    # We resample the daily prices to get the last price of each month ('M'),
    # then calculate the percentage change.
    monthly_returns = stock_prices.resample('M').last().pct_change().dropna()

    # 2. Align the date index format
    monthly_returns.index = monthly_returns.index.to_period('M')

    # 3. Merge the two datasets on their date index
    merged_data = pd.merge(monthly_returns, fama_french,
                           left_index=True, right_index=True, how='inner')

    # 4. Calculate excess returns for each stock
    # Excess Return = Stock Return - Risk-Free Rate (RF)
    for col in merged_data.columns:
        if col not in ['MKT_RF', 'SMB', 'HML', 'RF']:
            merged_data[f'{col}_excess'] = merged_data[col] - merged_data['RF']

    print("Data preprocessing complete.")
    return merged_data


# --- Main Execution ---
if __name__ == "__main__":
    stock_prices, fama_french_data = load_data(
        STOCK_PRICES_PATH, FAMA_FRENCH_PATH)

    if stock_prices is not None and fama_french_data is not None:
        preprocessed_df = preprocess_data(stock_prices, fama_french_data)

        # Save the final preprocessed data
        preprocessed_df.to_csv(OUTPUT_PATH)
        print(f"Preprocessed data saved to {OUTPUT_PATH}")
        print("\n--- Preprocessed Data Head ---")
        print(preprocessed_df.head())
