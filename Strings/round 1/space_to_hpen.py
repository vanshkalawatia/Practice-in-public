# 10. Replace every space with a hyphen without using replace().

string = "he llo wo r ld"
hyphen = ""

for i in string:
    if i == " ":
        hyphen = hyphen + "-"
    else:
        hyphen = hyphen + i
print(hyphen)
