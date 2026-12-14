# Program to count characters in a file
file = open("sample.txt", "r")
content = file.read()
file.close()
print("Total characters:", len(content))
