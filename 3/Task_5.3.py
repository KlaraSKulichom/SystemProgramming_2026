def isSymmetric(n, matrix):
    return all(matrix[i][j] == matrix[j][i] for i in range(n) for j in range(n))

print(isSymmetric(3, [[0, 1, 2], [1, 5, 3], [2, 3, 4]]))
print(isSymmetric(3, [[0, 0, 0], [0, 0, 0], [1, 0, 0]]))