# 12. Extract all digits from "abc123def45" and sum them.

string = "abc123def45"

num = 0

for i in string:
    if i.isdigit():
        num += int(i)

print(num)
