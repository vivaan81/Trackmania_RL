# M7: Evaluation, Generalisation and Overfitting

Name / roll number: Vivaan Singhania / 25B2136

**Q1** What are the training, validation and test sets each used for?

Answer:
Training: used for learning the parameters
Validation: used to pick between models, like a mock exam, so that no model is chosen as successful just because of luck on the test set
Test: used for finally checking the evaluation, that is how good the model is able to perform on general unseen data

**Q2** Train error is 1 and test error is 25. What is happening? Give two fixes.

Answer:
This is overfitting: the model performs really well on the training set but horribly on the test set, because it has been tuned too closely to the training data
Fix 1: use a simpler model, such as a lower degree
Fix 2: use more data, which reduces overfitting

**Q3** Code: fit polynomials of degree 1, 3 and 12 to noisy data and compare 5-fold cross-validation scores.

Answer:
```python
import numpy as np
from sklearn.linear_model import LinearRegression
from sklearn.model_selection import KFold, cross_val_score
from sklearn.pipeline import make_pipeline
from sklearn.preprocessing import PolynomialFeatures, StandardScaler

# generate noisy data from a degree 3 curve
rng = np.random.default_rng(0)
x = rng.uniform(-3, 3, 40)
y = x ** 3 - 4 * x + rng.normal(0, 3, 40)
X = x.reshape(-1, 1)

folds = KFold(n_splits=5, shuffle=True, random_state=0)

for degree in [1, 3, 12]:
    model = make_pipeline(PolynomialFeatures(degree), StandardScaler(), LinearRegression())
    scores = -cross_val_score(model, X, y, cv=folds, scoring="neg_mean_squared_error")
    model.fit(X, y)
    train_mse = np.mean((model.predict(X) - y) ** 2)
    print("degree", degree, "train MSE", round(train_mse, 1), "cross-validation MSE", round(scores.mean(), 1))
```
Results (MSE, lower is better):
Degree 1: train 34.5, cross-validation 37.2. Both are high, so it is underfitting
Degree 3: train 10.0, cross-validation 12.1. Both are low and close, so it is the best
Degree 12: train 8.7, cross-validation 18.4. Lowest train error but worse on unseen data, so it is overfitting

**Q4** Design a fair comparison between a learned driver and a rule-based baseline.

Answer:
Tracks: choose tracks which were not a part of the training set of the learned driver. To not cheat the rule-based driver, we do not pick a track ourselves to be bad for its rules, instead we set aside several tracks before building either driver or pick them at random, including simple ones
Tuning: neither driver gets tuned on these tracks
Judging: both drivers get the same car, conditions and number of attempts, and we compare both the lap time and how often they crash
