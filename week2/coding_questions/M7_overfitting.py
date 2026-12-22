import numpy as np
from sklearn.linear_model import LinearRegression
from sklearn.preprocessing import PolynomialFeatures
from sklearn.pipeline import make_pipeline
from sklearn.model_selection import cross_val_score

r = np.random.default_rng(0)
X = r.uniform(-1, 1, (30, 1))
y = np.sin(3*X[:, 0]) + r.normal(0, 0.2, 30)

# Medium
def model(degree):
    """Pipeline: polynomial features then linear regression"""
    # TODO
    raise NotImplementedError

# Hard
def cv_mse(degree, X, y):
    """Mean 5-fold cross-validation MSE"""
    # TODO
    raise NotImplementedError

if __name__ == "__main__":
    for d in (1, 3, 15):
        print(d, cv_mse(d, X, y))
    assert cv_mse(3, X, y) < cv_mse(1, X, y)
    print("All checks passed")
