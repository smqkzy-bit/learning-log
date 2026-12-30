#(想办法比较多个字符串的公共前缀，先考虑两个字符串的公共前缀)
def common_prefix(a, b):
    
    limit = min(len(a), len(b))
    prefix = ""
    
    for i in range(limit):
        if a[i] == b[i]:
            prefix += a[i]
        else:
            break
    return prefix

#（两个字符串的公共前缀已经比较，
words = ["flower", "flow", "flight"]
prefix = words[0]

for word in words[1:]:
    prefix = common_prefix(prefix, word)

print(f"The common prefix is: {prefix}")    