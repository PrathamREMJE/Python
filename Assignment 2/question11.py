# Program to copy even-numbered lines
file = open("sample.txt", "r")
lines = file.readlines()
file.close()
file = open("even_lines.txt", "w")
for i in range(len(lines)):
    if (i + 1) % 2 == 0:
        file.write(lines[i])
file.close()
print("Even lines copied")
file = open("even_lines.txt", "r")
print(file.read(), end="")
file.close()
