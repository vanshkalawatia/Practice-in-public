# 6. Check if two strings are anagrams.

string1 = "hello world"
string2 = "hlol  dweor"

freq = {}
freq2 = {}


for i in string1:
    if i not in freq:
        freq[i] = 1
    else:
        freq[i] += 1

for i in string2:
    if i not in freq2:
        freq2[i] = 1
    else:
        freq2[i] += 1

if freq == freq2:
    print(True)
else:
    print(False)
