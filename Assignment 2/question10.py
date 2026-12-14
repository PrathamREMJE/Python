# Program to compare two files
file = open("file1.txt", "r")
content1 = file.read()
file.close()
file = open("file2.txt", "r")
content2 = file.read()
file.close()
if content1 == content2:
    print("Identical")
else:
    print("Files are not Identical")
