import numpy as np


r = np.random.default_rng(0)
speed = r.uniform(0, 100, 200)
brake = (speed > 63).astype(int)

# Easy
def rule(speed):
    """Hand-written rule: 1 if speed > 50 else 0, for an array"""
    return (speed > 50).astype(int)

# Medium
def learn_threshold(speed, brake):
    """Try thresholds 0..100, return the most accurate one"""
    thresholds = range(101)
    accuracy = [np.mean((speed > t).astype(int) == brake) for t in thresholds]
    return thresholds[np.argmax(accuracy)]

if __name__ == "__main__":
    assert list(rule(np.array([40, 60]))) == [0, 1]
    assert abs(learn_threshold(speed, brake) - 63) <= 1
    print("All checks passed")
