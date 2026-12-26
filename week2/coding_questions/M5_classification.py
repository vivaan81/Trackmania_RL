import numpy as np
from sklearn.linear_model import LogisticRegression

r = np.random.default_rng(0)
X = r.uniform(0, 1, (1000, 2))
y = (X[:, 0] - X[:, 1] + r.normal(0, 0.2, 1000) > 0.5).astype(int)

# Easy
def counts(y, p):
    """Return TP, FP, FN, TN"""
    tp = int(((y == 1) & (p == 1)).sum())
    fp = int(((y == 0) & (p == 1)).sum())
    fn = int(((y == 1) & (p == 0)).sum())
    tn = int(((y == 0) & (p == 0)).sum())
    return tp, fp, fn, tn

# Medium
def precision_recall(y, p):
    """Return precision, recall"""
    tp, fp, fn, tn = counts(y, p)
    return tp / (tp + fp), tp / (tp + fn)

# Hard
def predict_at(X, y, t):
    """Fit logistic regression, predict 1 if probability >= t"""
    model = LogisticRegression().fit(X, y)
    return (model.predict_proba(X)[:, 1] >= t).astype(int)

if __name__ == "__main__":
    assert counts(np.array([1,0,1,0]), np.array([1,1,0,0])) == (1,1,1,1)
    assert precision_recall(y, predict_at(X, y, 0.2))[1] > precision_recall(y, predict_at(X, y, 0.5))[1]
    print("All checks passed")
