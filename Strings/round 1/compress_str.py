# 17. Compress "aaabbc" into "a3b2c1".

string = " heeelllooonavyaaaa"

freq = {}

for i in string:
    if i not in freq:
        freq[i] = 1
    else:
        freq[i] += 1

comp_str = ""
for key, value in freq.items():
    comp_str = comp_str + str(key) + str(value)

print(comp_str)
