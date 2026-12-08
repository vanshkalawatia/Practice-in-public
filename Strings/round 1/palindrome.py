# 2. Check if a string is a palindrome (ignore case and spaces).

string = input("Enter the string: ")

cleanstring = string.replace(" ", "")

print(cleanstring)

if cleanstring == cleanstring[::-1]:
    print(True)
else:
    print(False)
