#1.
def reverseWovels(line):
    v = [c for c in line if c.lower() in 'aeiou']
    return ''.join(v.pop() if c.lower() in 'aeiou' else c for c in line)

print(reverseWovels(input()))


