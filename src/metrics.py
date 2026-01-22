import numpy as np

def compute_returns(prices):
    return prices.pct_change()

def compute_volatility(returns):
    return returns.std().values[0]

def compute_max_drawdown(prices):
    cumulative = (1 + prices.pct_change()).cumprod()
    rolling_max = cumulative.cummax()
    drawdown = (cumulative - rolling_max) / rolling_max
    return drawdown.min().values[0]
