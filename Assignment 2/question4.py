# Program to print the third line
file = open("myfile.txt", "r")
lines = file.readlines()
file.close()
print(lines[2], end="")
