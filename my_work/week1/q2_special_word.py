from collections import Counter


def is_special(word):
    if len(word) % 2 != 0:
        return False
    even_positions = word[1::2]  # positions 2, 4, 6, ... counting from 1
    first_half = word[: len(word) // 2]
    # Counter compares letter frequencies and ignores order.
    return Counter(even_positions) == Counter(first_half)


print(is_special(input().strip()))
