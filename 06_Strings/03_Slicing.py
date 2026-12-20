# Extract 
# Python
# Backend
# Developer

text = "Python Backend Developer"
print(text[0:6])
print(text[7:13])
print(text[15:24])


# print first and last using indexing
username = "developer123"

print(username[0])
print(username[len(username) -1])

# Reverse
word = "Django"
print(word[::-1])


# Every Second Character
word = "ABCDEFGHIJ"

print(word[0::2])

# backend Style problem 
order_id = "ORD20260831MUM12345"

# Using Indexing slicing/ extract 
# ORD
# 20260831
# MUM
# 12345

print(order_id[0:3])
print(order_id[3:11])
print(order_id[11:14])
print(order_id[14:18])

# what will each produce 
text = "Python"

print(text[:2]) #Py
print(text[2:]) # thon
print(text[-3:]) # Pyt
print(text[::2]) # Pto
print(text[::-1]) # nohtyP

#  Extract username components
username = "developer_amit_24"
print(username[0:9])
print(username[10:14])
print(username[16:])

# Email extraction.
email = "amit@gmail.com"

print(email[0:4])
print(email[5:10])
print(email[11:])

# Mask a mobile number
mobile = "1234567890123456"

visible_digits = 4

masked = '*' * (len(mobile) - visible_digits) + mobile[-visible_digits:]

print(masked)

# Reverse a string using loop
word = "Python"

for char in range(len(word)-1,-1,-1):
    print(word[char])


# Extract Empoyee Coode Components

employee_code = "EMP-MUM-2026-00452"

employee_codes = employee_code.split('-')
print(employee_codes[0])
print(employee_codes[1])
print(employee_codes[2])
print(employee_codes[3])

for i in employee_codes:
    print(i)