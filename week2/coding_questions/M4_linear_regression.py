import numpy as np
from sklearn.linear_model import LinearRegression
from sklearn.metrics import mean_squared_error

r = np.random.default_rng(0)
X = r.uniform(0, 1, (200, 1))
y = 80*X[:, 0]**2 + r.normal(0, 2, 200)

# Easy
def fit_line(X, y):
    """Return a fitted LinearRegression"""
    # TODO
    raise NotImplementedError

# Medium
def error(model, X, y):
    """Mean squared error"""
    # TODO
    raise NotImplementedError

# Hard
def add_square(X):
    """Return columns [x, x squared] to fix underfitting"""
    # TODO
    raise NotImplementedError

if __name__ == "__main__":
    a = error(fit_line(X, y), X, y)
    Z = add_square(X)
    assert error(fit_line(Z, y), Z, y) < a / 3
    print("All checks passed")
