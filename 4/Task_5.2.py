def f(t1, t2):
    if t1 == t2:
        return True
    n = max(len(t1), len(t2))
    for i in range(n):
        v1 = t1[i] if i < len(t1) else None
        v2 = t2[i] if i < len(t2) else None
        if v1 != v2:
            print(f"Узел {i}: {v1} != {v2}")
    return False

print(f([1, 2, 3], [1, 2, 3]))
print(f([1, 2, None], [1, None, 2]))
print(f([3, 2, 3], [3, 3, 2]))