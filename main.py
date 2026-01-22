import pandas as pd
from src.data_loader import fetch_price_data
from src.analysis import analyze_event

# Load event data
events = pd.read_csv("data/events.csv")
events['event_date'] = pd.to_datetime(events['event_date'])

# Fetch market price data (S&P 500)
prices = fetch_price_data(
    ticker="^GSPC",
    start_date="2023-01-01",
    end_date="2023-12-31"
)

# Run analysis for each event
for _, event in events.iterrows():
    result = analyze_event(
        prices=prices,
        event_date=event['event_date'],
        window_days=event['window_days']
    )

    print(f"\nEvent: {event['event_name']}")
    print(result)
    print("-" * 40)
