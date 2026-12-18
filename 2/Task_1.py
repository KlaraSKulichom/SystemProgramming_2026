def findIndex(listNum, targetValue):
    return sum(1 for x in listNum if x < targetValue)

print(findIndex([1, 3, 5, 6], 5))
print(findIndex([1, 3, 5, 6], 2))
print(findIndex([1, 3, 5, 6], 7))