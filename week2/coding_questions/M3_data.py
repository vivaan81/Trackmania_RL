import numpy as np
import pandas as pd

r = np.random.default_rng(0)
df = pd.DataFrame({'speed': r.uniform(0, 200, 100), 'surface': r.choice(['road', 'dirt'], 100), 'brake': r.integers(0, 2, 100)})
df.loc[:4, 'speed'] = np.nan

# Easy
def count_missing(df):
    """Total number of missing values"""
    # TODO
    raise NotImplementedError

# Medium
def encode(df):
    """One-hot encode 'surface', return a new DataFrame"""
    # TODO
    raise NotImplementedError

# Hard
def split_fill(df):
    """Split 80/20 in order, fill missing speed in both with the TRAIN median. Return train, test"""
    # TODO
    raise NotImplementedError

if __name__ == "__main__":
    assert count_missing(df) == 5
    assert {'surface_road', 'surface_dirt'} <= set(encode(df).columns)
    a, b = split_fill(df)
    assert (len(a), len(b)) == (80, 20) and a.speed.notna().all()
    print("All checks passed")
