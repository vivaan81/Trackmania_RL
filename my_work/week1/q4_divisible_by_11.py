import numpy as np

digits = np.array(input().split(), dtype=np.int64)

# Rule for 11: add and subtract digits alternately, starting from the right.
# The number is divisible by 11 exactly when that result is.
reversed_digits = digits[::-1]
alternating_sum = reversed_digits[::2].sum() - reversed_digits[1::2].sum()

print(bool(alternating_sum % 11 == 0))
