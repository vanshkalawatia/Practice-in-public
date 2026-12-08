# 11. Check if a string is only digits, only letters, or alphanumeric.

string = "234424 2"

if string.isdigit():
    print("Only digits")

elif string.isalpha():
    print("Only letters")

elif string.isalnum():
    print("Alphanumeric")

else:
    print("Contains spaces or special characters")
