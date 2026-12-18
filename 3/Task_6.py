def maxSquare(matrix):
    n = len(matrix)
    m = len(matrix[0]) if n else 0
    dp = [[0] * m for _ in range(n)]
    best, bi, bj = 0, 0, 0
    for i in range(n):
        for j in range(m):
            if matrix[i][j] == "1":
                dp[i][j] = 1 if i == 0 or j == 0 else min(dp[i-1][j], dp[i][j-1], dp[i-1][j-1]) + 1
                if dp[i][j] > best:
                    best, bi, bj = dp[i][j], i, j
    sq = [[matrix[i][j] for j in range(bj - best + 1, bj + 1)] for i in range(bi - best + 1, bi + 1)] if best else []
    return best * best, sq

print(*maxSquare([["1","0","1","0","0"],["1","0","1","1","1"],["1","1","1","1","1"],["1","0","0","1","0"]]), sep='\n')
print(*maxSquare([["0","1"],["1","0"]]), sep='\n')
print(*maxSquare([["0"]]), sep='\n')