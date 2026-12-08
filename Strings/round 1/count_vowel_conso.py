# 3. Count vowels and consonants in a string.

string = input("Enter the string to Count Vowel and Consonants: ")

vowels = "aeiouAEIOU"

vowel = 0
connsonant = 0
for i in string:
    if i in vowels:
        vowel += 1
        print(f"{i} : Vowel")
    elif i.isalpha() and i not in vowels:
        connsonant += 1
        print(f"{i} : Consonant")

print(f"Total Vowel: {vowel}")
print(f"Total Consonant : {connsonant}")
