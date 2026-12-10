# 22. Format a name and age using f-string, format(), and %.

name = "Idoit"
name2 = "Another Idoit"
print(f"Hello, {name}")

new_name = "Hello, {}. Glad to meet {}.".format(name, name2)
print(new_name)

new_str_name = "Hello, {a}, Glad to meet {b}.".format(a=name, b=name2)
print(new_str_name)

new_one = "Hello, %s. Glad to meet %s" % (name, name2)
