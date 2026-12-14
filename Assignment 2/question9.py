# Program to count word frequency
file = open("sample.txt", "r")
content = file.read()
file.close()
words = content.lower().split()
freq = {}
for word in words:
    word = word.strip(".,!?;:")
    if word in freq:
        freq[word] = freq[word] + 1
    else:
        freq[word] = 1
print(freq)
