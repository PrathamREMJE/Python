# Program to print line numbers
file = open("sample.txt", "r")
lines = file.readlines()
file.close()
for i in range(len(lines)):
    print(str(i + 1) + "-" + lines[i].strip())
