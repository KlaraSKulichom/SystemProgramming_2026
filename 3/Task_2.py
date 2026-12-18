def f(matrix, diag=True):
    n = len(matrix)
    return [matrix[i][i] if diag else matrix[n - 1 - i][i] for i in range(n)]

print(*f([[1, 2, 3], [4, 5, 6], [7, 8, 9]]))
print(*f([[1, 2, 3], [4, 5, 6], [7, 8, 9]], diag=False))