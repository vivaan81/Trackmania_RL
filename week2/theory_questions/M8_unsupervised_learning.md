# M8: Clustering and Dimensionality Reduction

Name / roll number: Vivaan Singhania / 25B2136

**Q1** How does clustering differ from classification?

Answer:
Classification: supervised, the categories are decided in advance and we have examples marked with them, so the model learns to put a new point into one of them
Clustering: unsupervised, nothing is marked. The algorithm groups points which are close or similar, and we work out afterwards what each group means
In short, classification learns known categories and clustering discovers groups

**Q2** Points 1, 2, 8, 10 and starting centroids 1 and 8: do one K-means iteration.

Answer:
Assign: 1 and 2 go with centroid 1, 8 and 10 go with centroid 8
Update: new centroids are (1 + 2) / 2 = 1.5 and (8 + 10) / 2 = 9

**Q3** Speed ranges 0 to 300 and steering -1 to 1. What happens in K-means without scaling?

Answer:
If we don't scale it properly, steering makes almost no difference in the clustering, whereas speed makes all the difference because its numbers are on a larger scale, since K-means groups points by distance
Fix: scale both features to a similar range first, for example 0 to 1

**Q4** Code: run K-means (k = 3) on two driving features, plot clusters, then explain how PCA would help with 20 features.

Answer:
```python
import numpy as np
import matplotlib.pyplot as plt
from sklearn.cluster import KMeans
from sklearn.preprocessing import StandardScaler

# generate driving data: speed and steering for straights, gentle turns and sharp turns
rng = np.random.default_rng(0)
speed = np.concatenate([rng.normal(250, 20, 50), rng.normal(170, 20, 50), rng.normal(80, 15, 50)])
steering = np.concatenate([rng.normal(0, 0.05, 50), rng.normal(0.4, 0.1, 50), rng.normal(0.8, 0.1, 50)])
X = np.column_stack([speed, steering])

# scale so that speed does not dominate
X_scaled = StandardScaler().fit_transform(X)

kmeans = KMeans(n_clusters=3, n_init=10, random_state=0)
labels = kmeans.fit_predict(X_scaled)

for c in range(3):
    print("cluster", c, "points", (labels == c).sum(), "mean speed and steering", X[labels == c].mean(axis=0).round(2))

plt.scatter(speed, steering, c=labels)
plt.xlabel("speed")
plt.ylabel("steering")
plt.show()
```
PCA is used for dimensionality reduction. With 20 features we cannot plot the clusters, so PCA combines them into a few new features (for example 2) that keep as much of the variation in the data as possible. We can then plot them and run K-means on them. The features should be scaled first
