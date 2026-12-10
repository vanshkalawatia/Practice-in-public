# 29. Count occurrences of a substring, including overlapping ones.

string = "Banana"
substrin = "ana"

lensub = len(substrin)

index = []

for i in range(len(string) - lensub + 1):
    if string[i : i + lensub] == substrin:
        index.append(i)

print(index)
