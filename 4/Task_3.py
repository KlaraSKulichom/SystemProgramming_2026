def isUTF8(filename):
    with open(filename) as f:
        for line in f:
            nums = list(map(int, line.split()))
            if not nums:
                continue
            first = nums[0]
            if first < 128:
                n = 1
            elif 192 <= first <= 223:
                n = 2
            elif 224 <= first <= 239:
                n = 3
            elif 240 <= first <= 247:
                n = 4
            else:
                return False
            if len(nums) != n:
                return False
            for b in nums[1:]:
                if not (128 <= b <= 191):
                    return False
    return True

print(isUTF8('codeUTF-8.txt'))