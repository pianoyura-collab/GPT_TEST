# Currency Exchange Rate Fetcher

A Python script to fetch historical exchange rates for multiple currencies against USD using Yahoo Finance.

## Features

- Fetch exchange rates for EUR, GBP, AED, RUB, and KZT against USD
- Configurable start and end dates
- Support for different time intervals (daily, weekly, monthly, etc.)
- Export data to CSV files
- Display latest rates summary

## Installation

Install the required dependencies:

```bash
pip install -r requirements.txt
```

## Usage

### Basic Usage

Run the script with default settings (last 30 days):

```bash
python fetch_currency_rates.py
```

### Custom Usage in Your Code

```python
from fetch_currency_rates import fetch_currency_rates, display_latest_rates

# Define your parameters
currencies = ['EUR', 'GBP', 'AED', 'RUB', 'KZT']
start_date = "2024-01-01"
end_date = "2024-12-31"

# Fetch the data
results = fetch_currency_rates(
    currencies=currencies,
    start_date=start_date,
    end_date=end_date,
    interval='1d'  # Daily data
)

# Display latest rates
display_latest_rates(results)

# Access specific currency data
if 'EUR' in results:
    eur_data = results['EUR']
    print(eur_data.head())
```

### Parameters

- **currencies**: List of currency codes (e.g., `['EUR', 'GBP', 'AED', 'RUB', 'KZT']`)
- **start_date**: Start date in format `'YYYY-MM-DD'`
- **end_date**: End date in format `'YYYY-MM-DD'`
- **interval**: Data interval (default: `'1d'`)
  - Valid intervals: `1m`, `2m`, `5m`, `15m`, `30m`, `60m`, `90m`, `1h`, `1d`, `5d`, `1wk`, `1mo`, `3mo`

### Currency Pair Format

The script uses Yahoo Finance ticker format:
- **EURUSD=X**: Euro to US Dollar
- **GBPUSD=X**: British Pound to US Dollar
- **AEDUSD=X**: UAE Dirham to US Dollar
- **RUBUSD=X**: Russian Ruble to US Dollar
- **KZTUSD=X**: Kazakhstani Tenge to US Dollar

The rate shows how many USD equals 1 unit of the foreign currency.

## Output

The script returns a dictionary where:
- **Keys**: Currency codes (e.g., 'EUR', 'GBP')
- **Values**: Pandas DataFrames containing:
  - Open: Opening rate
  - High: Highest rate of the period
  - Low: Lowest rate of the period
  - Close: Closing rate
  - Volume: Trading volume
  - Date index

## Example Output

```
Fetching exchange rates from 2024-01-01 to 2024-12-31

Fetching data for EUR/USD...
✓ Successfully fetched 250 records for EUR/USD
Fetching data for GBP/USD...
✓ Successfully fetched 250 records for GBP/USD
...

============================================================
LATEST EXCHANGE RATES (Currency/USD)
============================================================
EUR/USD: 1.0856 (as of 2024-12-31)
GBP/USD: 1.2745 (as of 2024-12-31)
AED/USD: 0.2723 (as of 2024-12-31)
RUB/USD: 0.0102 (as of 2024-12-31)
KZT/USD: 0.0021 (as of 2024-12-31)
============================================================
```

## Saving Data to CSV

Uncomment the following line in the `main()` function to save data to CSV files:

```python
save_to_csv(results, output_dir="currency_data")
```

## License

MIT License
