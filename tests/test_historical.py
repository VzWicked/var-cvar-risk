import pandas as pd
import pytest
from historical import historical_var_cvar


def test_hand_example():
    returns = pd.DataFrame({"x": [2, -1, -6, 0.5, 1, -2, 3, -0.5, 0, -1.5, 1.5]}) / 100
    var, cvar = historical_var_cvar(returns, [1], 0.9)
    assert var == pytest.approx(0.02)
    assert cvar == pytest.approx(0.04)