# 18. Find all indexes of a substring in a string.

string = "Banana"
substrin = "ana"

start = 0

index = []

for i in range(len(string)):
    if string[i] == substrin[start]:
        if start == len(substrin) - 1:
            index.append(i - start)
            start = 0
        else:
            start += 1
    else:
        start = 0

print(index)
