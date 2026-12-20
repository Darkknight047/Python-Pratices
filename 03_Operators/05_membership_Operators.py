# Q1
print("a" in "ChatGPT")  # True

# Q2
print("GPT" in "ChatGPT") #True

# Q3
print(5 in [1, 2, 3, 4, 5]) # True

# Q4
print("age" in {"name": "John", "age": 25}) # True

# Q5
print(25 in {"name": "John", "age": 25}) # False as it checks keys

# Q6
print(25 in {"name": "John", "age": 25}.values()) # True as it is explicitly mentioned using .values()

# Q7
print("python" not in {"python", "java", "c++"}) # True

# Q8 (Reasoning)
# Why is checking `"banana" in my_set` generally faster than `"banana" in my_list` when
# both contain a million elements?
# because in list the python checks each an every element until the value is match.
# and in set it uses hash which directly looks up to the value.