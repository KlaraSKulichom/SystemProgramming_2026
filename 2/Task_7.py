def groupAnagrams(words):
    d = {}
    for w in words:
        key = ''.join(sorted(w.lower()))
        d.setdefault(key, []).append(w)
    return [sorted(v) for v in sorted(d.values(), key=lambda x: sorted(x))[::-1]]

print(groupAnagrams(["eat", "tea", "tan", "ate", "nat", "bat"]))
print(groupAnagrams(["a"]))