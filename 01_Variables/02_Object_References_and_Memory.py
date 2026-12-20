# Question 1
# Predict the output before running.

a = 50 # a = 50
b = a  # b = 50

# id of variable a and b will be same as they both are referring to the same object i.e 50
print(a) # 50
print(b) # 50
print(id(a)) # 140720661793224
print(id(a)) # 140720661793224

# Question 2
# Predict the output.

a = 50 # a = 50
b = a  # b = 50
a = 100 # a = 100

print(a) # 50
print(b) # 50
print(a) # 100
print(b) # 50

# Here the value of b will not be changed as the same is referring to the first object i.e 50
# and later on it was not updated

# Question 3
# What will this print?

a = [10, 20]
b = a
b.append(30)

print(a) # [10, 20, 30]
print(b) # [10, 20, 30]

# In this case it is updating the referenced object and not the value basically b is referring to object [10, 20]
# due to which the object at that memory is been updated in the python to [10, 20]in memory location

# Question 4
# Predict the output.

a = [1, 2]
b = [1, 2]

print(a == b) # ==  Compares the Values output :- True
print(a is b) # is checks that both the variables are referring to the same memory address in the python or not.
#  output :-  False

# Question 5
# Predict the output.

a = [1, 2]

b = a

# explanation Same as above
print(a == b) # ==  Compares the Values output :- True
print(a is b) # Output :-  True
