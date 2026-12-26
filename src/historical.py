import numpy as np
from portfolio import portfolio_returns

def historical_var_cvar(returns, weights, alpha):
    """Return the VaR and CVaR of a data set based on the weights and percentile searched"""

    r_p = portfolio_returns(returns, weights)
    q = np.quantile(r_p, round(1-alpha,10))
    var = -q
    tail = r_p[r_p <= q]
    cvar = -tail.mean() # or -sum(tail) / len(tail)
    return var, cvar
