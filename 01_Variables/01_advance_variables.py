# Multiple Variable assignment

# here it is a shortcut to assign values in python as below code
# here Python allows you to assign multiple variables in one line.
# Python matches values from left to right.
x,y,z = 1,2,3
print(x)
print(y)
print(z)

# Assigning the same value to multiple variables.

a=b=c=d=0
print(a)
print(b)
print(c)
print(d)

# Swapping 01_Variables most famous Python Interview question.
#  Traditional Method

x = 10
y =20

temp = x
x = y
y = temp
print(x)
print(y)

#  So here above we have saved one variables values to update it later and use it so that we can
# swap the value later on with the other variable easily.

#  Now Python Method of assigning the values easily.

x = 10
y = 20

x,y =  y,x
print("Printing x value ",x)
print("Printing y value ",y)

# Common Mistake
# Many beginners think Python executes this left to right.
# It does not.
# Python first creates the values on the right-hand side, then assigns them to the variables on the left.
# This is an important concept you'll see again when working with tuples and unpacking.


# Dynamic Typing.
# Dynamic typing is basically python does not have a fixed variable type like sql and java where we declare the
# datatype of a variable first and then it is fixed but in python  it can be changed later on as per the users value.

#  Python simply changes what the varible refers to in the memory as the value changes for the variable.
# for eg : -

a = "shivam"
print (a)
a = 24
print(a)

# type() Function
#  Type function is used for checking the datatype of the variable and see what the python is storing in the variable.

a = "Shivam"
print(type(a))

b = 24
print(type(b))

# id() funciton.
"""
What is id()?
It returns the identity of the object that a variable refers to.
For now, think of it as an identifier that lets us distinguish one object from another.
We'll revisit this when we study objects, mutability, and memory.
"""

x = 10

print(id(x))

# Constants
"""
Python doesn't have true constants.
Instead, developers use uppercase names by convention.
"""

PI = 3.14159

GST_RATE = 18

MAX_USERS = 100
'''
This tells other programmers:
"Please don't change these values."
Python won't stop you if you do, but it's considered bad practice.
'''

#  Reserved Keywords
# We cannot use Reserved keywords in the python to use it as an variable

# for eg :- class

# This will raise a SyntaxError
# class = "shivam"


#  XYZ test
