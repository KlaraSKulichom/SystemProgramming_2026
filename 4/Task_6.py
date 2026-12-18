def hanoi(n, a=1, b=2, c=3):
    if n == 0:
        return []
    return hanoi(n - 1, a, c, b) + [(a, c)] + hanoi(n - 1, b, a, c)

for move in hanoi(3):
    print(move)