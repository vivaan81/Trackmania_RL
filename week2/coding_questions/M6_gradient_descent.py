import numpy as np


r = np.random.default_rng(0)


# Easy
def loss(w):
    """(w - 4) squared"""
    return (w - 4) ** 2

# Medium
def grad(w):
    """Derivative of the loss"""
    return 2 * (w - 4)

# Hard
def descend(lr, steps):
    """Start at w=0, return the list of losses"""
    w = 0
    losses = [loss(w)]
    for _ in range(steps):
        w = w - lr * grad(w)
        losses.append(loss(w))
    return losses

if __name__ == "__main__":
    assert loss(1) == 9 and grad(1) == -6
    assert descend(0.1, 50)[-1] < 0.01
    assert descend(1.1, 20)[-1] > 16
    print("All checks passed")
