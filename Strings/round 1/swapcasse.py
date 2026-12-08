# 9. Swap the case of every character without using swapcase().

string = "hello WorlD"

swap_string = ""

for i in string:
    if i.islower():
        swap_string = swap_string + i.upper()
    elif i.isupper():
        swap_string = swap_string + i.lower()
    else:
        swap_string = swap_string + i

print(swap_string)
print(string.swapcase())
