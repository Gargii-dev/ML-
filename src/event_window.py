import pandas as pd

def get_event_window(prices, event_date, window_days):
    """
    Extract price data around the event date.
    """
    event_date = pd.to_datetime(event_date)

    return prices.loc[
        event_date - pd.Timedelta(days=window_days):
        event_date + pd.Timedelta(days=window_days)
    ]
