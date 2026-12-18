def threeSum(listNums, targetValue):
    n = len(listNums)
    res = set()
    for i in range(n):
        for j in range(i + 1, n):
            for k in range(j + 1, n):
                if listNums[i] + listNums[j] + listNums[k] == targetValue:
                    res.add(tuple(sorted((listNums[i], listNums[j], listNums[k]))))
    return [list(t) for t in sorted(res)]

print(threeSum([-1, 0, 1, 2, -1, -4], 0))
print(threeSum([0, 1, 1], 0))
print(threeSum([0, 0, 0], 0))