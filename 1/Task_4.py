def lastWordLen(s):
    return len(s.rstrip(' .,!?;:').split()[-1])

print(lastWordLen(input()))