# 19. Check if a URL starts with "http" and ends with ".com".

url = "https://www.google.com"

if url[:4] == "http" and url[-4:] == ".com":
    print("Valid URL")
else:
    print("Invalid URL")
