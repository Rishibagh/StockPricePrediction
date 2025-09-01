import pandas as pd
import pandas_datareader.data as web
from datetime import datetime
import os

# --- Configuration ---
# We will download the Fama-French 3-Factor model data.
# The data is available for different frequencies (daily, weekly, monthly). We'll use monthly.
FAMA_FRENCH_MODEL = 'F-F_Research_Data_Factors'
START_DATE = '1926-07-01'  # Fama-French data starts from this date.

# --- Data Download ---


def download_fama_french_data(model, start_date):
    """
    Downloads Fama-French factor data from Kenneth French's data library.
    """
    print(f"Downloading Fama-French data: {model}")
    try:
        # The data is returned as a dictionary of DataFrames. We are interested in the monthly data.
        # The key for monthly data is 0.
        ff_data = web.DataReader(model, 'famafrench', start=start_date)[0]

        # The data is in percentage format, so we divide by 100.
        ff_data = ff_data / 100

        # Rename columns for clarity
        ff_data.rename(columns={'Mkt-RF': 'MKT_RF', 'SMB': 'SMB',
                       'HML': 'HML', 'RF': 'RF'}, inplace=True)

        print("Fama-French data download successful.")
        return ff_data
    except Exception as e:
        print(f"An error occurred while downloading Fama-French data: {e}")
        return None


# --- Main Execution ---
if __name__ == "__main__":
    # Download the Fama-French data
    fama_french_data = download_fama_french_data(FAMA_FRENCH_MODEL, START_DATE)

    # Save the data to a CSV file
    if fama_french_data is not None:
        # Ensure the data directory exists
        if not os.path.exists('data'):
            os.makedirs('data')

        output_path = 'data/fama_french_factors.csv'
        fama_french_data.to_csv(output_path)
        print(f"Fama-French data successfully saved to {output_path}")
