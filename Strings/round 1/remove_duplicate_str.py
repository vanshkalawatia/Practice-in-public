# 16. Remove duplicate characters, preserving order.

string = "Programming"

mod_string = ""

freq = {}

for i in string:
    if i not in freq:
        freq[i] = 1
        mod_string = mod_string + i
    else:
        freq[i] += 1


print(mod_string)
