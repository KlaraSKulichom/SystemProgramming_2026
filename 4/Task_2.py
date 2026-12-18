def medianByLine(filename):
    with open(filename) as f:
        lines = [l.strip() for l in f if l.strip()]
    print(len(lines))
    idx = int(input())
    nums = sorted(map(int, lines[idx - 1].split()[1:]))
    n = len(nums)
    med = (nums[n // 2 - 1] + nums[n // 2]) / 2 if n % 2 == 0 else float(nums[n // 2])
    print(med)

medianByLine('data.txt')