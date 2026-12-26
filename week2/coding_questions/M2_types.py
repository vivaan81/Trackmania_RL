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
    return LinearRegression().fit(X, y)

# Easy
def classification(X, y):
    """Return a fitted classifier"""
    return LogisticRegression().fit(X, y)

# Medium
def clustering(X):
    """Return 3 cluster labels without using y"""
    return KMeans(n_clusters=3, n_init=10, random_state=0).fit_predict(X)

if __name__ == "__main__":
    assert regression(X, y_num).score(X, y_num) > 0.99
    assert classification(X, y_cls).score(X, y_cls) > 0.9
    assert len(set(clustering(X))) == 3
    print("All checks passed")
