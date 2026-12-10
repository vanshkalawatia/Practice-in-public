# 26. Validate a basic email format without regex.

email = "vanshkalawatia@gmail.com"

if " " not in email:
    if email.count("@") == 1:
        part = email.split("@")
        if part[0] != "":
            if ".." not in email:
                print("Valid")
            else:
                print("Invalid")
        else:
            print("Invalid")
    else:
        print("Invalid")
else:
    print("Invalid")
