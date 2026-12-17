import re
text = "My contact number is 9876543210"
result = re.findall(r'\d+',text)
print(result)
