# What is an integer?
# Integer is an whole number that does not have decimals
# example :-
# 10 , -20,0, 1000

# Question 2
# Which of these are integers?
# 10
# 10.0
# -20
# 0
# "100"
# True
#  10,-20,0

# Question 3
# Predict the output.
a = 50
print(type(a))

# Question 4
# Predict the output.
# Will the two IDs be the same or different? Explain why.
a = 100
print(id(a)) # Int
a = 200
print(id(a)) # Int
'''
# The IDs will be different because Python does not modify
# the integer object 100.
# Instead, it creates (or reuses) the integer object 200
# and makes the variable 'a' refer to it.
# Since 'a' now refers to a different object,
# the IDs are different.
'''

# Question 5 ⭐ (Most Important)
# Why do we say integers are immutable?
# Explain it in your own words.

'''
Integers are immutable once the integer object has created it cannot be changed.

If we assign a new value to the variable the python does not modify the existing object instead it will change 
make the variable to refer that new object.

example:- 
'''
a = 10
print(id(a)) # 140721157702856
a = 20
print(id(a))  # 140721157703176

# Here above you can see that python has not updated the object instead it has made the variable to refer
# new object by creating or reusing the object 20