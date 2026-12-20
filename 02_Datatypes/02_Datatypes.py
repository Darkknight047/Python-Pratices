# Question 1
# What is Datatype.
# Datatype is a type of a object by which python understands what operation it hs to perform on the object.

# Question 2
# Why Do we Need datatype.
# we need datatype because of its type identification python knows what operation needs to be performed.

# Question 3
# Explain the difference between :-  10 and "10"
# 10 is int and "10" is a string

# Question 4
# Is a variable a data type?
# No variable is not a datatype the object which the variable references in python it has the datatype.

# Question 5
# Explain the difference between:
# Variable
# Object
# Data Type

# Use an example.

# a = "Shivam"

# here a is Variable which is basically a stores refrences of a object from refer values when we needed.
# "Shivam" is a value basically a object
# And we can see that "Shivam" is a string as we can know it is in " ".

# Question 6
# predict the output

a = 25
print(type(a)) # <class 'int'>

# Question 7
# Predict the output.

name = "shivam"
print(type(name)) # <class 'str'>

# Question 8
# Predict the output.

flag = True
print(type(flag))  # <class 'bool'>

# Question 9
#
# Create one variable of each type and print its type.
#
# int
# float
# string
# boolean
# list
# tuple
# set
# dictionary

integer = 24
print(type(integer))

f = 24.00
print(type(f))

s =  "Shivam"
print(type(s))

b = True
print(type(b))

l = [1,2,3]
print(type(l))

t = (1,2,3)
print(type(t))

s = set([1,2,3])
print(type(s))

d = {"name" :"Shivam", "age" : 24, "Field" : "IT"}
print(type(d))

# What does isinstance() do.
# isinstance() basically checks and confirm whether the object provided belongs to the specified
# class or not and it returns output in boolean
# and as type() only checks the objects exact type isinstance() checks objects type or inheritance.

# for eg:-
print(isinstance(True,int))
# as Boolean inherits from class int and Python in eternally considers true == 1 for arithmetic operations
# It will return True.


# Question 11
# Predict the output.

print(isinstance(10,int)) # True

# Question 12
# Predict the output.

print(isinstance(10.5,float)) # True

# Question 13
# Predict the output.

print(isinstance("Python", str)) # True

# Question 14
# Predict the output.
print(isinstance([1,2,3], list)) # True

# Question 15
# Predict the output.
print(isinstance((1,2,3), tuple))  #True

# Question 16
# Predict the output.
print(isinstance({1,2,3}, set)) # True

# Question 17
# What is the difference between: type() and isinstance()
# The difference between type() and isinstance() is that type provides the exact type of the
# object and isinstance cross checks the type of the variable /object provided and
# returns output in boolean.

# Question 18
# Predict the output.

print(type(True)) # boolean because True is boolean

# Question 19
# Predict the output.

print(type(True) == bool) # True because True is boolean

# Question 20
# Predict the output.
print(type(True) == int)  # False because True =  boolean and boolean != int

# Question 21
# Predict the output.
print(isinstance(True,bool)) # True = Boolean

# Question 22
# Predict the output.
print(isinstance(True,int))
# True because isinstance checks the type of the object provided and basically True == 1 in python and
# False == 0 and as boolean inherits from class int due to which True == 1 == int

#Question 23
# Why does Python treat: True == 1  during arithmetic
#  Python treats True and False as 1 and 0 during arithmetic operation because boolean is getting
# inherit form class int

a = (True,False,True,True)
print(sum(a))

# Question 24
# Predict the output.
print(True + 10 ) # 11 , True = 1 and 1 + 10 = 11

# Question 25
# Predict the output.
print(False + 10) # 10, Flase ==0 and 0 + 10 = 10

# Question 26
# Predict the output.
a = 10
b = 10.0
print(a == b)  # True because the whole value is same i.e 10
print(a is b)  # False because 10 and 10.0 are different objects because one is an integer object and the other is a float object.

# Question 27
# Predict the output.
a = 1
b = True
print( a ==b)
# True Because as Python considers True = 1 due to which 1 = 1

# Question 28
# Predict the output.
print(isinstance(10,float)) # False because it is in integer.

# Question 29
# Predict the output.
print(isinstance("10", int)) # False because it is not an Integer it is a string

# Question 30 ⭐ (Interview Question)
# Explain the following in your own words:

print(type(True) == int) # False because True is Boolean
print(isinstance(True,int))
# True because True is considered as 1 due to its class inheritance of int by python


# Without running the code, predict the output:
a = 10
b = True
c = 10.0

print(type(a)) # int
print(type(b)) # bool
print(type(c)) # float

print(a == c) # True as the whole value is same i.e 10
print(a is c) # False as the new object is created in the memory in python

print(isinstance(b, bool))  # True
print(isinstance(b, int))  # True Due to its class inheritance.

print(True + False + 10)  # 11




# isinstance() checks whether a object belongs to the specified class or not and it returns values in Boolean.

print(isinstance(True, bool))
print(isinstance(True, int))
