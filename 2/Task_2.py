def removeDuplicates(listNum):
    seen = set()
    unique = []
    for x in listNum:
        if x not in seen:
            seen.add(x)
            unique.append(x)
    return len(unique), unique + [None] * (len(listNum) - len(unique))

print(*removeDuplicates([1, 1, 2]), sep='\n')
print(*removeDuplicates([0, 0, 1, 1, 2, 2, 3]), sep='\n')