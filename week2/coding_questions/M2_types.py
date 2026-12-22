import numpy as np
from sklearn.linear_model import LinearRegression, LogisticRegression
from sklearn.cluster import KMeans

r = np.random.default_rng(0)
X = r.uniform(0, 1, (200, 2))
y_num = 100*X[:, 0] + 20
y_cls = (X[:, 0] > X[:, 1]).astype(int)

# Easy
def regression(X, y):
    """Return a fitted regression model"""
    # TODO
    raise NotImplementedError

# Easy
def classification(X, y):
    """Return a fitted classifier"""
    # TODO
    raise NotImplementedError

# Medium
def clustering(X):
    """Return 3 cluster labels without using y"""
    # TODO
    raise NotImplementedError

if __name__ == "__main__":
    assert regression(X, y_num).score(X, y_num) > 0.99
    assert classification(X, y_cls).score(X, y_cls) > 0.9
    assert len(set(clustering(X))) == 3
    print("All checks passed")
