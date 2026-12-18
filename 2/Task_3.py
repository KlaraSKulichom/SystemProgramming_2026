def findRange(listNum, targetValue):
    if targetValue not in listNum:
        return [-1, -1]
    return [listNum.index(targetValue), len(listNum) - 1 - listNum[::-1].index(targetValue)]

print(findRange([5, 7, 7, 8, 8, 8, 8, 10], 8))
print(findRange([5, 7, 7, 8, 8, 8, 8, 10], 3))