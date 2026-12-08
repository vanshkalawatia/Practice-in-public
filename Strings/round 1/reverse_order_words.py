# 14. Reverse the order of words in a sentence.


senstence = "YO navya how are you? me i am fine"

print(senstence)

words = senstence.split(" ")
reve_sentence = ""
reve_sentence = " ".join(words[::-1])
print(reve_sentence)
