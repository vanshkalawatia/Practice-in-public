# 8. Convert "hello world" to "Hello World" in three different ways.

string = "hello world"

# Method 1

print(string.title())

# Method 2

lists = string.split()

for i in lists:
    i.capitalize()
    print(i.capitalize(), end=" ")

print()

# Method 3

words = string.split()

for i in range(len(words)):
    words[i] = words[i][0].upper() + words[i][1:]

print(" ".join(words))
