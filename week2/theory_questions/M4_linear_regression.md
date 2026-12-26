# M4: Linear Regression

Name / roll number: Vivaan Singhania / 25B2136

**Q1** In speed = w * throttle + b, what do w and b mean?

Answer:
w: the amount that the speed goes up for 1 unit increase in throttle
b: the speed of the car when the throttle is 0

**Q2** For y = [10, 20, 30] and predictions [12, 18, 33], compute residuals (y - prediction) and MSE.

Answer:
Residuals: 10 - 12 = -2, 20 - 18 = 2, 30 - 33 = -3
MSE: ((-2)^2 + 2^2 + (-3)^2) / 3 = (4 + 4 + 9) / 3 = 17/3 = 5.67

**Q3** Code: with scikit-learn, fit speed from throttle and brake on data you generate. Plot actual against predicted.

Answer:
```python
import numpy as np
import matplotlib.pyplot as plt
from sklearn.linear_model import LinearRegression

# generate data: throttle from 0 to 1, brake is 0 or 1
rng = np.random.default_rng(0)
throttle = rng.uniform(0, 1, 100)
brake = rng.integers(0, 2, 100)
speed = 150 * throttle - 40 * brake + 60 + rng.normal(0, 10, 100)

# fit speed from throttle and brake
X = np.column_stack([throttle, brake])
model = LinearRegression()
model.fit(X, speed)
predicted = model.predict(X)
print("w:", model.coef_, "b:", model.intercept_)

# plot actual against predicted
plt.scatter(speed, predicted)
plt.plot([speed.min(), speed.max()], [speed.min(), speed.max()], "r--")  # perfect predictions
plt.xlabel("actual speed")
plt.ylabel("predicted speed")
plt.show()
```

**Q4** A straight line has high error on both train and test when speed levels off at high throttle. Diagnose and fix.

Answer:
Diagnosis: underfitting. The error is high on both train and test because a single straight line is too simple, it cannot bend where the speed levels off
Fix: set a threshold on throttle, and after that point use a different equation of the line (piecewise linear), with a flatter line above the threshold
