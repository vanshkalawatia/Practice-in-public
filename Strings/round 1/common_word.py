# 28. Find the most common word in a paragraph.

paragraph = """Python is a versatile programming language.
It is widely used for backend development, data analysis, and automation.
Triple quotes let you write multi-line text naturally."""

word_freq = {}

words = paragraph.split(" ")

for word in words:
    if word not in word_freq:
        word_freq[word] = 1
    else:
        word_freq[word] += 1

max_freq = max(word_freq, key=word_freq.get)

print(max_freq)
