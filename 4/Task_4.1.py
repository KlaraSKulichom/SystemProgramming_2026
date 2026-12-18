def isSymmetricTree(tree):
    def check(l, r):
        if l is None and r is None:
            return True
        if l is None or r is None:
            return False
        return tree[l] == tree[r] and check(2 * l + 1 if 2 * l + 1 < len(tree) else None, 2 * r + 2 if 2 * r + 2 < len(tree) else None) and check(2 * l + 2 if 2 * l + 2 < len(tree) else None, 2 * r + 1 if 2 * r + 1 < len(tree) else None)
    def check2(i, j):
        if i >= len(tree) and j >= len(tree):
            return True
        if i >= len(tree) or j >= len(tree):
            return False
        if tree[i] != tree[j]:
            return False
        return check2(2 * i + 1, 2 * j + 2) and check2(2 * i + 2, 2 * j + 1)
    return check2(1, 2)

print(isSymmetricTree([1, 2, 2, 3, 4, 4, 3]))
print(isSymmetricTree([1, 2, 2, None, 3, None, 3]))