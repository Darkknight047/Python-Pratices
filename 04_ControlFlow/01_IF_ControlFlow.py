# Interview Questions
# What is control flow?
# Control Flow is the order in which a program executes its statements. By default, Python executes
# code sequentially from top to bottom, but control flow statements such as if, loops, functions
# and exceptions can change that execution path.

# What is an if statement?
# An if statement is a conditional control flow statement that executes a block of code
# only when the given condition evaluates to True.
# for eg :- age >= 18
# print("You can vote)")

# Why is indentation important in Python?
# Python uses indentation to define blocks of code. It tells Python which statements belong
# to a particular block, such as an if statement, loop, or function.

# What is the difference between sequential execution and conditional execution?
# sequential execution is basically where the lines of code execute from top to bottom.
# Conditional execution is basically where the line of code are executed based on condition
# met and skipped if not met

# What are truthy and falsy values?
# Python considers Most objects as truthy except certain values that Python treats as falsy.
# below are the falsy values and everything else is truthy values

# False
# 0
# 0.0
# ''
# ""
# []
# {}
# set()
# None


# Why is if users: preferred over if len(users) > 0:?
# Because it is more pythonic way to code and additionally if it is null or empty the block of code will
# not either way executed.

# Q1 Predict the Output
age = 20
if age >= 18:
    print("Adult") # Adult

# Q2 Predict the Output
age = 15
if age >= 18:
    print("Adult") # No Output as the block of code not executed

# Q3 Predict the Output
name = ""

if name:
    print(f"Hello {name}") # No Output

print("Done") # Done

# Q4 Predict the Output
numbers = [1,2,3]

if numbers:
    print("List is not empty")

# Q5 Why does this work.
users = []

if users:
    print("users Found") # False as the list is empty

 # Q6 What's wrong with this code?
age = 18

if age == 18: # Here it should be comparison operator == instead of assignment operator =
    print("Eligible")

# Q7 (Coding)
# Write a program that asks the user to enter their age and prints:
# "Eligible to Vote" if age is 18 or above.
# (We'll add else in the next topic, so for now don't handle the other case.)

age = 15

if age >= 18:
    print("Eligible to Vote")


# Q8 Why do you think Python chose indentation instead of {} braces?
# Think about readability, consistency, and code quality rather than just syntax.
# Python is designed to make the code more readable and easy to understandable due to its indentation and
# code format
