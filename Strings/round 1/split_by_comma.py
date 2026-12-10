# 20. Split "a,b,,c" by comma and handle the empty item.

string = "a,b,,c"

sp_list = string.split(",")

print(sp_list)

parts = [part for part in string.split(",") if part]

print(parts)
