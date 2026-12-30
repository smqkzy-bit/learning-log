def is_palindrome(x):
    s = str(x)
    left = 0
    right = len(s) - 1
    while left < right:
        if s[left] != s[right]:
            return False
        left += 1
        right -= 1
    return True    

print(is_palindrome(121))
print(is_palindrome(-121))
print(is_palindrome(10))