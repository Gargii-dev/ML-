import yfinance as yf
import pandas as pd

def fetch_price_data(ticker, start_date, end_date):
    """
    Fetch historical price data and return a clean price series.
    """
    data = yf.download(ticker, start=start_date, end=end_date)

    # Handle MultiIndex columns (common for indices like ^GSPC)
    if isinstance(data.columns, pd.MultiIndex):
        data.columns = data.columns.get_level_values(0)

    # Use Adj Close if available, else fallback to Close
    if 'Adj Close' in data.columns:
        price = data[['Adj Close']].rename(columns={'Adj Close': 'price'})
    else:
        price = data[['Close']].rename(columns={'Close': 'price'})

    return price
