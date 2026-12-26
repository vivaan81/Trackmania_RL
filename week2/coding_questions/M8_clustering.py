import numpy as np
from sklearn.cluster import KMeans
from sklearn.preprocessing import StandardScaler
from sklearn.decomposition import PCA

r = np.random.default_rng(0)
X = np.c_[r.uniform(0, 300, 200), r.uniform(-1, 1, 200)]

# Easy
def scale(X):
    """Standardize each column"""
    return StandardScaler().fit_transform(X)

# Medium
def cluster(X, k):
    """Scale, then return K-means labels"""
    return KMeans(n_clusters=k, n_init=10, random_state=0).fit_predict(scale(X))

# Hard
def reduce(X):
    """Scale, then reduce to 1 dimension with PCA"""
    return PCA(n_components=1).fit_transform(scale(X))

if __name__ == "__main__":
    assert np.allclose(scale(X).std(0), 1)
    assert len(set(cluster(X, 3))) == 3
    assert reduce(X).shape == (200, 1)
    print("All checks passed")
