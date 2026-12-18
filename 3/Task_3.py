def nextOffice(listPapers, k):
    s = sum(listPapers)
    k %= s
    for i, x in enumerate(listPapers):
        if k < x:
            return i
        k -= x
    return 0

print(nextOffice([5, 1, 5], 22))
print(nextOffice([3, 4, 1, 2], 25))