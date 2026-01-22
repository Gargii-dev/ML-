from src.event_window import get_event_window
from src.metrics import compute_returns, compute_volatility, compute_max_drawdown

def analyze_event(prices, event_date, window_days):
    """
    Analyze market impact around a given event.
    """
    window_prices = get_event_window(prices, event_date, window_days)

    returns = compute_returns(window_prices)

    results = {
        "average_return": returns.mean().values[0],
        "volatility": compute_volatility(returns),
        "max_drawdown": compute_max_drawdown(window_prices)
    }

    return results
