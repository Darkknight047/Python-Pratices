"""Interview Questions
What is the purpose of the else statement?
Else Statement is used to execute the output if the IF Statement block is not executed

Can an else exist without an if?
No

Does else have a condition?
No else does not have an codition instead it just executes the below line of code in its block.

Can both if and else execute in the same decision?
No Only one can be executed at once.

Why is if...else better than writing two separate if statements in opposite conditions?
It is faster to execute and understand
"""

# Q1
# Predict the output.
age = 25

if age >= 18:
    print("Adult") #Adult
else:
    print("Minor")

# Q2
# Predict the output.
age = 10
if age >= 18:
    print("Adult")
else:
    print("Minor") # Minor
print("Done") # Done

# Q3
# Predict the output
name = ""
if name :
    print("Welcome")
else:
    print("Name Missing") # name Missing

# Q4
# Predict the output
marks = 70

if marks >= 35:
    print("Passed") # Passed
else:
    print("Failed")

# Q5
# Why can only one block execute in an if...else statement? Explain in your own words.
# Because only one condition can be met at a time and additionally else will not be executed
# if IF statement meets

# Q6
# What's wrong with this code?
"""
age = 20
if age >= 18:
    print("Adult")
        else:
         print("Minor")
         
"""
# Wrong indentation leaves to difficult readability and python considers it into the same block of code.

# Q7 (Coding)
# Write a program that:
# Takes a number.
# If the number is even, print "Even Number".
# Otherwise print "Odd Number".
# (Hint: use %.)

num = int(input("Enter the number: "))

if num % 2 == 0:
    print("Your Number is Even ")
else:
    print("Your Number is Odd")

# Q8 (Reasoning)

# Suppose you're building a login API.

# Which is better?

# option 1
"""
if password == saved_password:
    print("Login")
else:
    print("Invalid")
    
"""

# Option 2

"""

if password == saved_password:
    print("Login")

if password != saved_password:
    print("Invalid")

Which would you choose, and why?
"""

# Option 1 because it is more readable and additonally it makes lesser to code


