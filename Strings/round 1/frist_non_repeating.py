# 5. Find the first non-repeating character.

string = "hello world"

freq = {}

first = None
for i in string:
    if i not in freq:
        freq[i] = 1
    else:
        freq[i] += 1

for value in freq.items():
    if 1 in value:
        first = value[0]
        break

print(first)
