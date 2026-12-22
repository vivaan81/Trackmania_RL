import numpy as np
from sklearn.linear_model import LogisticRegression

r = np.random.default_rng(0)
X = r.uniform(0, 1, (1000, 2))
y = (X[:, 0] - X[:, 1] + r.normal(0, 0.2, 1000) > 0.5).astype(int)

# Easy
def counts(y, p):
    """Return TP, FP, FN, TN"""
    # TODO
    raise NotImplementedError

# Medium
def precision_recall(y, p):
    """Return precision, recall"""
    # TODO
    raise NotImplementedError

# Hard
def predict_at(X, y, t):
    """Fit logistic regression, predict 1 if probability >= t"""
    # TODO
    raise NotImplementedError

if __name__ == "__main__":
    assert counts(np.array([1,0,1,0]), np.array([1,1,0,0])) == (1,1,1,1)
    assert precision_recall(y, predict_at(X, y, 0.2))[1] > precision_recall(y, predict_at(X, y, 0.5))[1]
    print("All checks passed")
