# 13. Find the longest word in a sentence.


sentence = "Hi navya How are YOu and Some @$@ to / , ."

words = sentence.split(" ")
maxlen = 0

for i in words:
    length = len(i)
    maxlen = max(maxlen, length)

print(maxlen)
