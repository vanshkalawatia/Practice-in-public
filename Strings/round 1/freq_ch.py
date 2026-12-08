# 4. Count the frequency of each character.

string = "hello world"

freq = {}

for i in string:
    if i not in freq:
        freq[i] = 1
    else:
        freq[i] = freq[i] + 1

print(freq)
