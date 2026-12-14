# Program to write and read content
file = open("welcome.txt", "w")
file.write("Welcome to the magical world of Python")
file.close()
file = open("welcome.txt", "r")
content = file.read()
file.close()
print(content)
