def f(t1, t2):
    if len(t1) != len(t2):
        return False
    return t1 == t2

print(f([1, 2, 3], [1, 2, 3]))
print(f([1, 2, None], [1, None, 2]))
print(f([3, 2, 3], [3, 3, 2]))