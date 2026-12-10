# 27. Implement a Caesar cipher (shift each letter by n).

string = "abcde"
shift = 5

lower = "abcdefghijklmnopqrstuvwxyz"
upper = "ABCDEFGHIJKLMNOPQRSTUVWXYZ"

res = []

for ch in string:
    if ch in upper:
        new_index = (upper.index(ch) + shift) % 26
        res.append(upper[new_index])
    elif ch in lower:
        new_index = (lower.index(ch) + shift) % 26
        res.append(lower[new_index])
    else:
        res.append(ch)

new_str = "".join(res)

print(new_str)
