def dayOfMonth(s):
    m = ['jan','feb','mar','apr','may','jun','jul','aug','sep','oct','nov','dec']
    return f"{int(s[8:10])} {m[int(s[5:7])-1]}"

print(dayOfMonth(input()))