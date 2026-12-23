"""Portfolio construction: portfolio returns, variance and volatility"""
import numpy as np


def portfolio_returns(returns, weights):
    """Return the daily portfolio returns R_P = R w (using simple returns"""
    weights = np.asarray(weights)
    return returns @ weights

def portfolio_variance(cov, weights):
    """Return the variance of the portfolio"""
    w = np.asarray(weights)
    return w @ cov @ w

def portfolio_volatility(cov, weights):
    """Return the volatility of the portfolio"""
    return np.sqrt(portfolio_variance(cov, weights))