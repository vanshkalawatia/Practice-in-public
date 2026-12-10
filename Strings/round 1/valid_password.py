# 30. Validate a password: min 8 chars, upper, lower, digit, special character.


password = "1aA#345678"
lower = "abcdefghijklmnopqrstuvwxyz"
upper = "ABCDEFGHIJKLMNOPQRSTUVWXYZ"
digit = "1234567890"
special_chr = "!@#$%^&*"

has_upper = any(c.isupper() for c in password)
has_lower = any(c.islower() for c in password)
has_digit = any(c.isdigit() for c in password)
has_special = any(not c.isalnum() for c in password)
not_has_space = any(not c.isspace() for c in password)


if (
    len(password) >= 8
    and has_lower
    and has_upper
    and has_digit
    and has_special
    and not_has_space
):
    print("Valid pass")
else:
    print("INVALID PASS")
