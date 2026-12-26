# M6: Loss Functions and Learning

Name / roll number: Vivaan Singhania / 25B2136

**Q1** How does a loss function differ from an evaluation metric?

Answer:
Loss function: a measure that tells the computer how far it is from the answer we wanted. It is not exactly just the difference, it can be anything we want, for example a square if we want bigger differences to be amplified. It has to change smoothly so that it can guide learning
Evaluation metric: just a check of how good our answer is, as a score. It only has to mean something to us, like accuracy

**Q2** 800 samples, batch size 32, 10 epochs: how many iterations?

Answer:
Iterations per epoch: 800 / 32 = 25
Total iterations: 25 * 10 = 250

**Q3** L(w) = (w - 4)^2, w = 0, learning rate 0.1. Do two gradient descent steps.

Answer:
Slope of the loss: dL/dw = 2(w - 4)
Update: new w = old w - learning rate * slope
Step 1: slope = 2(0 - 4) = -8, w = 0 - 0.1 * (-8) = 0.8, loss = 10.24
Step 2: slope = 2(0.8 - 4) = -6.4, w = 0.8 - 0.1 * (-6.4) = 1.44, loss = 6.55

**Q4** Code: plot loss curves for a small, good and too large learning rate on L(w) = (w - 4)^2. Explain each.

Answer:
```python
import matplotlib.pyplot as plt

def losses(lr, steps=30):
    w = 0
    history = [(w - 4) ** 2]
    for _ in range(steps):
        w = w - lr * 2 * (w - 4)  # 2 * (w - 4) is the slope of the loss
        history.append((w - 4) ** 2)
    print("lr", lr, "final w", w, "final loss", history[-1])
    return history

for lr, name in [(0.01, "small"), (0.1, "good"), (1.1, "too large")]:
    plt.plot(losses(lr), label=f"{name} (lr = {lr})")

plt.yscale("log")  # the losses differ hugely in size
plt.xlabel("step")
plt.ylabel("loss")
plt.legend()
plt.show()
```
Small (0.01): the loss goes down, but very slowly, because each step is tiny. It is still far from the minimum after 30 steps
Good (0.1): the loss goes down quickly and w gets very close to 4
Too large (1.1): every step jumps past the minimum and lands further away than before, so the loss keeps increasing
