def longestCommonPrefix(words):
    if not words:
        return ""
    words = [w.lower() for w in words]
    prefix = words[0]
    for w in words[1:]:
        while not w.startswith(prefix):
            prefix = prefix[:-1]
            if not prefix:
                return '""'
    return prefix

print(longestCommonPrefix(["flight", "fLat", "FLOW", "flexible"]))
print(longestCommonPrefix(["hexlet", "Pycharm", "programming", "python", "SOFTWARE"]))