def makeMatrix(rows, cols, values):
    nums = list(map(int, values.split()))
    return [nums[i * cols:(i + 1) * cols] for i in range(rows)]

print(makeMatrix(3, 3, "1 2 3 4 5 6 7 8 9"))
print(makeMatrix(2, 4, "1 1 1 1 0 0 0 0"))