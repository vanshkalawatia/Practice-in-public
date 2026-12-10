# 21. Join a list of words into a sentence and into a CSV line.

words = ["I", "am", "Idoit."]

sentence = " ".join(words)

print(sentence)

csv = ",".join(sentence.split(" "))

print(csv)
