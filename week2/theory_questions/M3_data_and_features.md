# M3: Data, Features and Preparing a Dataset

Name / roll number: Vivaan Singhania / 25B2136

**Q1** Classify as numerical or categorical: speed, road surface, gear, steering angle.

Answer:
Numerical: speed, steering angle
Categorical: road surface, gear

**Q2** A speed column has missing values and one reading of 99999. How do you handle each?

Answer:
Missing values: insert the average of the values just before and just after (interpolation), with the rows kept in time order
99999: treat it as a missing value, since it is not a real reading, and fill it the same way

**Q3** Code: make a CSV of 20 rows (speed, distance, surface, brake) with some missing values. Load it in pandas, report missing values, encode surface and split 60/20/20.

Answer:
```python
import pandas as pd

# make a CSV of 20 rows, with some values left empty
data = {
    "speed": [120, 95, None, 180, 60, 150, 200, None, 85, 170, 130, 75, 160, 110, None, 190, 100, 140, 65, 175],
    "distance": [50, 30, 80, 20, None, 45, 15, 60, 90, 25, 55, 70, 35, None, 40, 10, 65, 50, 85, 30],
    "surface": ["road", "dirt", "road", "ice", "road", "dirt", "road", "ice", "dirt", "road",
                "road", "dirt", "ice", "road", "dirt", "road", "ice", "road", "dirt", "road"],
    "brake": [0, 1, 0, 1, 0, 1, 1, 0, 0, 1, 0, 0, 1, 0, 1, 1, 0, 1, 0, 1],
}
pd.DataFrame(data).to_csv("driving.csv", index=False)

# load it and report missing values
df = pd.read_csv("driving.csv")
print(df.isna().sum())

# encode surface into one 0/1 column per type
df = pd.get_dummies(df, columns=["surface"], dtype=int)

# shuffle, then split 60/20/20
df = df.sample(frac=1, random_state=0)
train, val, test = df.iloc[:12], df.iloc[12:16], df.iloc[16:]
print(len(train), len(val), len(test))
print(df.head())
```

**Q4** Frames from the same lap are randomly split into train and test. Why is this leakage, and what is a better split?

Answer:
It is kind of leakage because frames from the same lap are not exactly independent, so there is a very direct correlation between the training and testing frames. Since the frames can be really similar, the model can overfit to them and the test score will not show it
A better split is to divide the laps themselves into training and testing
