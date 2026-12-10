# 18. Find all indexes of a substring in a string.

string = "Banana"
substrin = "ana"

lensub = len(substrin)

index = []

for i in range(len(string) - lensub + 1):
    if string[i : i + lensub] == substrin:
        index.append(i)

print(index)
