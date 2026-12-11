# 7. Convert a decimal number to binary, octal, hex, and back.

# Decimal to Binary


num = 5

temp = []
if num == 0:
    binary = 0
else:
    num = abs(num)

    while num > 0:
        rem = num % 2
        temp.append(str(rem))
        num = num // 2

binary = "".join(reversed(temp))

print(binary)
