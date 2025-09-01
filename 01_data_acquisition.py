import yfinance as yf
import pandas as pd
from datetime import datetime

# --- Configuration ---
# You can change these tickers to any stocks you are interested in.
# It's good to pick stocks from different sectors.
TICKERS = ['AAPL', 'MSFT', 'GOOGL', 'JPM', 'V', 'JNJ', 'PG']
MARKET_INDEX = '^GSPC'  # S&P 500 Index
ALL_TICKERS = TICKERS + [MARKET_INDEX]

# Set the date range for the data
END_DATE = datetime.now().strftime('%Y-%m-%d')
START_DATE = (datetime.now() - pd.DateOffset(years=10)).strftime('%Y-%m-%d')

# --- Data Download ---


def download_stock_data(tickers, start_date, end_date):
    """
    Downloads historical stock price data from Yahoo Finance.
    """
    print(f"Downloading data for: {', '.join(tickers)}")
    try:
        # yfinance now defaults to auto_adjust=True, which returns only the adjusted close prices.
        # We no longer need to select the 'Adj Close' column.
        data = yf.download(tickers, start=start_date, end=end_date)

        # Check if data was downloaded successfully
        if data.empty:
            print("Error: No data downloaded. Check ticker symbols and date range.")
            return None

        print("Data download successful.")
        return data
    except Exception as e:
        print(f"An error occurred: {e}")
        return None


# --- Main Execution ---
if __name__ == "__main__":
    # Download the data
    stock_data = download_stock_data(ALL_TICKERS, START_DATE, END_DATE)

    # Save the data to a CSV file for later use
    if stock_data is not None:
        # Create a directory to store data if it doesn't exist
        import os
        if not os.path.exists('data'):
            os.makedirs('data')

        output_path = 'data/stock_prices.csv'
        stock_data.to_csv(output_path)
        print(f"Data successfully saved to {output_path}")
