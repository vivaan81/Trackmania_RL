n = int(input())

number = 1
for row in range(1, n + 1):
    # Row number `row` holds `row` consecutive integers.
    print(*range(number, number + row))
    number += row
