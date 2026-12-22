import numpy as np


r = np.random.default_rng(0)
speed = r.uniform(0, 100, 200)
brake = (speed > 63).astype(int)

# Easy
def rule(speed):
    """Hand-written rule: 1 if speed > 50 else 0, for an array"""
    # TODO
    raise NotImplementedError

# Medium
def learn_threshold(speed, brake):
    """Try thresholds 0..100, return the most accurate one"""
    # TODO
    raise NotImplementedError

if __name__ == "__main__":
    assert list(rule(np.array([40, 60]))) == [0, 1]
    assert abs(learn_threshold(speed, brake) - 63) <= 1
    print("All checks passed")
