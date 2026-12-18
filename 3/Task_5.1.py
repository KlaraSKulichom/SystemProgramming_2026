def findInMatrix(matrix, target):
    idx = [[i, j] for i, row in enumerate(matrix) for j, val in enumerate(row) if val == target]
    return len(idx), idx

print(findInMatrix([[5, 7], [3, 7]], 7))
print(findInMatrix([[5, 7], [3, 7]], 10))