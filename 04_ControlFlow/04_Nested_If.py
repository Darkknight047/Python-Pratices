"""Interview Questions

What is a nested if statement?
nested if is a block of code where another if conditon is written in If Condition.

Why do we use nested if?
We use nested if when the second decision depends on the first decision.

Examples:

User exists → then check password.
Age ≥ 18 → then check license.
Payment successful → then generate invoice.

The key word is dependency, not just "multiple conditions."

What is the difference between nested if and if...elif...else?
In if...elif...else if one conditon is met then python does not executes other block and in nested if
other inner if is dependent on outer if

Can an inner if execute if the outer if is False?
NO.

How many levels of nested if are allowed in Python?
Python doesn't define a language limit for nesting, but extremely deep nesting is discouraged
because it makes code hard to read and maintain.

Why can excessive nesting make code difficult to maintain?
if there is multiple nested if in the code then wit will be difficult to debug.
"""
from logging import exception
from sys import exception
# Practice Questions

# Q1
age = 20
has_license = True

if age >= 18:
    if has_license:
        print("Drive") # True

# Q2
age = 16
has_license = True
if age >= 18:
    if has_license:
        print("Drive")
print("Done") # Done

# Q3
logged_in = True
premium_user = True

if logged_in:
    if premium_user:
        print("Premium Content")
    else:
        print("Basic Content")

# Q4
user_exists =  False
password_correct = True

if user_exists: # The code stops here only here its check the Truthy and falsy.
    if password_correct:
        print("Password correct")

# Q5
# What is the difference between these two programs?

# Program A
if user_exists:
    if password_correct:
        print("Login")

# Program B

if user_exists:
    print("User Found")

if password_correct:
    print("Password Correct")

# Program A is nested If block and Program B is Individual Code of block where the each if statement
# is not dependenton each  other outcome.
# we can use them as per our requirement where program a can be used in system like banks and program b can
# also be used individually

# Q6
# What's wrong with this code?
age = 20

if age >= 18:
# print("Adult")  # Indentaiton error

    if True:
        print("Welcome")

"""
Q7 (Coding)

Write a program that:

Asks the user for their age.
Asks if they have a driving license (yes or no).
If age is at least 18:
If they have a license, print "You can drive."
Otherwise, print "You need a valid driving license."
Otherwise, print "You are not old enough to drive."

"""

try:
    age =  int(input("Enter You Age: "))
    driving_license = input("Do You have Driving Licnese (Yes or No):").strip().lower()
    if age >= 18:
        if driving_license in "yes":
            print("You can Drive")
        else:
            print("You are not old enough to drive.")
    else:
        print("You are not old enough to drive.")

except exception as e :
    print("Enter Valid Age")

"""
Q8 (Reasoning)
You're building a banking application.

The system should:
Check whether the account exists.
If it exists, check whether the entered PIN is correct.
If the PIN is correct, allow withdrawal.

Would you use:
if...elif...else
or
Nested if
Explain your reasoning.

# I will use Nested if as the conditions are dependent on the outcome of the previous conditons 
so using nested if makes sense instead of if...elif...else

"""