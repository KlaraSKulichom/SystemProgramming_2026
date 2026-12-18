def shift(s, nums):
    total = sum(nums)
    res = ''
    for i, c in enumerate(s):
        res += chr((ord(c) - 97 + total) % 26 + 97)
        total -= nums[i]
    return res

print(shift("abc", [3, 5, 9]))
print(shift("aaa", [1, 2, 3]))