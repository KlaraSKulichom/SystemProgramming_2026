def f(tree):
    def check(i, j, parent=None):
        if i >= len(tree) and j >= len(tree):
            return True
        if i >= len(tree) or j >= len(tree):
            return False
        if tree[i] != tree[j]:
            print(f"Данные расходятся в узле {i} (несовпадающие значения: {tree[i]}, {tree[j]})")
            return False
        return check(2 * i + 1, 2 * j + 2) and check(2 * i + 2, 2 * j + 1)
    return check(1, 2)

print(f([1, 2, 2, 3, 4, 4, 3]))
print(f([1, 2, 2, None, 3, None, 3]))