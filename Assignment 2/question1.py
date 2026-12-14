# Program to read the first line
file = open("sample.txt", "r")
line = file.readline()
file.close()
print(line, end="")