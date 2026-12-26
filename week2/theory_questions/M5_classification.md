# M5: Classification

Name / roll number: Vivaan Singhania / 25B2136

**Q1** Give one binary and one multiclass classification task in racing.

Answer:
Binary: if the racetrack has two separate paths to go from, predicting which path to take depending on the speed at the intersection
Multiclass: predicting which gear we should be in depending on the speed

**Q2** A model outputs P(brake) = 0.4. What is the decision at thresholds 0.5 and 0.3?

Answer:
Threshold 0.5: don't brake, since 0.4 is below 0.5
Threshold 0.3: brake, since 0.4 is above 0.3

**Q3** TP = 30, FP = 10, FN = 20, TN = 940. Compute accuracy, precision, recall and F1.

Answer:
Accuracy: (TP + TN) / total = (30 + 940) / 1000 = 0.97
Precision: TP / (TP + FP) = 30 / 40 = 0.75
Recall: TP / (TP + FN) = 30 / 50 = 0.6
F1: 2 * precision * recall / (precision + recall) = 2 * 0.75 * 0.6 / 1.35 = 0.67

**Q4** Code: train logistic regression on imbalanced brake data. Vary the threshold and choose one, explaining the cost of each error.

Answer:
```python
import numpy as np
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import confusion_matrix, precision_score, recall_score
from sklearn.model_selection import train_test_split

# generate imbalanced data: braking is rare, more likely when fast and close to a corner
rng = np.random.default_rng(0)
speed = rng.uniform(50, 250, 5000)
distance = rng.uniform(0, 200, 5000)
score = 0.04 * speed - 0.06 * distance - 5
brake = (rng.random(5000) < 1 / (1 + np.exp(-score))).astype(int)
print("share of braking frames:", brake.mean())

# split 60/20/20
X = np.column_stack([speed, distance])
X_train, X_rest, y_train, y_rest = train_test_split(X, brake, test_size=0.4, stratify=brake, random_state=0)
X_val, X_test, y_val, y_test = train_test_split(X_rest, y_rest, test_size=0.5, stratify=y_rest, random_state=0)

model = LogisticRegression(max_iter=1000)
model.fit(X_train, y_train)

# try different thresholds on the validation set
p_val = model.predict_proba(X_val)[:, 1]
best_t, best_cost = None, float("inf")
for t in [0.1, 0.2, 0.3, 0.4, 0.5, 0.6, 0.7]:
    pred = (p_val >= t).astype(int)
    tn, fp, fn, tp = confusion_matrix(y_val, pred).ravel()
    cost = 5 * fn + fp  # a missed brake is taken to be 5 times worse than a needless one
    print(t, "precision", round(precision_score(y_val, pred), 2),
          "recall", round(recall_score(y_val, pred), 2), "FP", fp, "FN", fn, "cost", cost)
    if cost < best_cost:
        best_t, best_cost = t, cost

# final check of the chosen threshold on the test set
pred = (model.predict_proba(X_test)[:, 1] >= best_t).astype(int)
print("chosen threshold", best_t, "test precision", round(precision_score(y_test, pred), 2),
      "recall", round(recall_score(y_test, pred), 2))
```
Chosen threshold: 0.1, as it had the lowest cost on the validation set
Cost of a false negative (should brake but doesn't): the car misses the corner and crashes, so I counted it as 5 times worse
Cost of a false positive (brakes when it shouldn't): the car only loses some time
