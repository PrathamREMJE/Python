# importing regex
import re
text = "My contact number is 9876543210"
result = re.findall(r'\d+',text)
print(result)

#Meta Characters and usage
#Basic characters matching
text = "Python is powerful"
print(re.findall("Python",text))
print(re.findall("power",text))

