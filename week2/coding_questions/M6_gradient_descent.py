import numpy as np


r = np.random.default_rng(0)


# Easy
def loss(w):
    """(w - 4) squared"""
    # TODO
    raise NotImplementedError

# Medium
def grad(w):
    """Derivative of the loss"""
    # TODO
    raise NotImplementedError

# Hard
def descend(lr, steps):
    """Start at w=0, return the list of losses"""
    # TODO
    raise NotImplementedError

if __name__ == "__main__":
    assert loss(1) == 9 and grad(1) == -6
    assert descend(0.1, 50)[-1] < 0.01
    assert descend(1.1, 20)[-1] > 16
    print("All checks passed")
