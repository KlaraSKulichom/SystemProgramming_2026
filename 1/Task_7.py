def minPairSum(n):
    s = str(n)
    a, b = s[0:2], s[2:4]
    return min(int(a), int(a[::-1])) + min(int(b), int(b[::-1]))

print(minPairSum(int(input())))