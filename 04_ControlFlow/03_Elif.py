"""
Interview Questions

What is elif?
Elif is used if there are conditions more than 2 to handle.

Why do we need elif?
If we have elif we can handle multiple conditions easily.

Can there be multiple elif statements?
Yes

Can an elif exist without an if?
No.

Does Python evaluate all elif conditions?
No if one conditon is matcehd in the if-elif-else ladder python does not execute all the condtiions.

Why does the order of conditions matter?
The order of condition matters because if any of the conditon is met then the further
conditons will not be executed.

What is the difference between multiple if statements and an if...elif...else chain?
both are same but i think elif make the code readilbilty good and easy to understand and if multiple if
statements are used python will execute all of them and check each conditon.

"""

# Q1
# Predict the output.

marks = 95

if marks >= 90:
    print("Grade A") # Grade A
elif marks >= 75:
    print("Grade B")
else:
    print("Fail")

# Q2
# Predict the output.
marks = 60

if marks >=90:
    print("Grade A")
elif marks >=75:
    print("Grade B")
elif marks >= 50:
    print("Grade C") # Grade C
else:
    print("Fail")

# Q3
# Predict the output.
age = 70

if age < 13:
    print("Child")
elif age < 18:
    print("teenager")
elif age < 60:
    print("Adult")
else:
    print("Senior Citizen") # Senior Citizen

# Q4
# What's wrong with this code?
marks = 95

if marks >= 50:
    print("Pass")

elif marks >= 90:
    print("Grade A")

# Python will never reach elif statement hat is why order of the condition matters.

# Q5
# Can an if...elif...else statement have:
# one if
# five elif
# no else
# Why?
# yes it can have the same we cn have multiple elif and if statements and no else statement but it is
# important to ahve if statement


# Q6
# What's the difference between:
"""
if condition1:
    ...

if condition2:
    ...

here above python will execute both the statements.

and 

if condition1:
    ...

elif condition2:
    ...
    
here above if condition is met the python will stop executing the further conditions
"""

# Q7 (Coding)
# Ask the user to enter a number.
# Print:
# "Positive" if number > 0
# "Negative" if number < 0
# "Zero" otherwise

num = int(input("Enter a number: "))

if num > 0:
    print("Positive Number :")
elif num<0:
    print("Negative Number :")
else:
    print("Zero")

"""

Q8 (Reasoning)
Suppose you're designing a payment system.
Payment status can be:
Success
Pending
Failed
Cancelled

Would you use:
Multiple if statements?
or
if...elif...else?

Explain why.

Ans:- if...elif...else statement because it will stop the further execution if the conditon is met
which will lower down the processing time.
"""


