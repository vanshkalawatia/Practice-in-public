# 15. Reverse each word but keep the word order.

sentence = "I ammbda parameter why the heck i am stuck in string."

words = sentence.split()

# Method 1
for i in range(len(words)):
    words[i] = words[i][::-1]


# Method 2

words = [i[::-1] for i in words]
rev_sentence = " ".join(words)

print(sentence)
print(rev_sentence)
