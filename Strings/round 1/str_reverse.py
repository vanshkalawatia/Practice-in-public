# Reverse a string using slicing, then using a loop.

s = "hello world"

# Slicing to reverse a string
print(s[::-1])


# the loop to reverse the string
for i in range(len(s)):
    print(s[len(s) - i - 1], end="")
