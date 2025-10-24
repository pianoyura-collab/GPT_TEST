"""
Currency Exchange Rate Fetcher using Yahoo Finance

This script fetches historical exchange rates for multiple currencies against USD
using the Yahoo Finance API (yfinance library).
"""

import yfinance as yf
import pandas as pd
from datetime import datetime, timedelta
from typing import Dict, Optional


def fetch_currency_rates(
    currencies: list[str],
    start_date: str,
    end_date: str,
    interval: str = "1d"
) -> Dict[str, pd.DataFrame]:
    """
    Fetch exchange rates for multiple currencies against USD.

    Parameters:
    -----------
    currencies : list[str]
        List of currency codes (e.g., ['EUR', 'GBP', 'AED', 'RUB', 'KZT'])
    start_date : str
        Start date in format 'YYYY-MM-DD'
    end_date : str
        End date in format 'YYYY-MM-DD'
    interval : str, optional
        Data interval (default: '1d')
        Valid intervals: 1m, 2m, 5m, 15m, 30m, 60m, 90m, 1h, 1d, 5d, 1wk, 1mo, 3mo

    Returns:
    --------
    Dict[str, pd.DataFrame]
        Dictionary with currency codes as keys and DataFrames with exchange rate data as values

    Note:
    -----
    Yahoo Finance quotes currency pairs as XXXUSD=X format where XXX is the currency code.
    The rate shows how many USD equals 1 unit of the foreign currency.
    """
    results = {}

    for currency in currencies:
        # Format: EURUSD=X means EUR to USD
        ticker_symbol = f"{currency}USD=X"

        try:
            print(f"Fetching data for {currency}/USD...")

            # Create ticker object
            ticker = yf.Ticker(ticker_symbol)

            # Fetch historical data
            hist_data = ticker.history(
                start=start_date,
                end=end_date,
                interval=interval
            )

            if not hist_data.empty:
                results[currency] = hist_data
                print(f"✓ Successfully fetched {len(hist_data)} records for {currency}/USD")
            else:
                print(f"✗ No data available for {currency}/USD")

        except Exception as e:
            print(f"✗ Error fetching data for {currency}/USD: {str(e)}")

    return results


def display_latest_rates(results: Dict[str, pd.DataFrame]) -> None:
    """
    Display the most recent exchange rates from the fetched data.

    Parameters:
    -----------
    results : Dict[str, pd.DataFrame]
        Dictionary with currency codes as keys and DataFrames as values
    """
    print("\n" + "="*60)
    print("LATEST EXCHANGE RATES (Currency/USD)")
    print("="*60)

    for currency, data in results.items():
        if not data.empty:
            latest_date = data.index[-1]
            latest_close = data['Close'].iloc[-1]
            print(f"{currency}/USD: {latest_close:.4f} (as of {latest_date.date()})")

    print("="*60 + "\n")


def save_to_csv(results: Dict[str, pd.DataFrame], output_dir: str = ".") -> None:
    """
    Save exchange rate data to CSV files.

    Parameters:
    -----------
    results : Dict[str, pd.DataFrame]
        Dictionary with currency codes as keys and DataFrames as values
    output_dir : str, optional
        Directory to save CSV files (default: current directory)
    """
    import os

    os.makedirs(output_dir, exist_ok=True)

    for currency, data in results.items():
        if not data.empty:
            filename = os.path.join(output_dir, f"{currency}_USD_rates.csv")
            data.to_csv(filename)
            print(f"Saved {currency}/USD data to {filename}")


def main():
    """
    Main function to demonstrate usage of the currency rate fetcher.
    """
    # Define currencies to fetch
    currencies = ['EUR', 'GBP', 'AED', 'RUB', 'KZT']

    # Define date range
    # Example: Last 30 days
    end_date = datetime.now().strftime('%Y-%m-%d')
    start_date = (datetime.now() - timedelta(days=30)).strftime('%Y-%m-%d')

    # You can also specify exact dates:
    # start_date = "2024-01-01"
    # end_date = "2024-12-31"

    print(f"Fetching exchange rates from {start_date} to {end_date}\n")

    # Fetch the data
    results = fetch_currency_rates(
        currencies=currencies,
        start_date=start_date,
        end_date=end_date,
        interval='1d'  # Daily data
    )

    # Display latest rates
    display_latest_rates(results)

    # Optionally save to CSV files
    # save_to_csv(results, output_dir="currency_data")

    # Example: Access specific currency data
    if 'EUR' in results:
        print("\nSample EUR/USD data (first 5 rows):")
        print(results['EUR'][['Open', 'High', 'Low', 'Close', 'Volume']].head())


if __name__ == "__main__":
    main()
