"""

Interview Questions
What is a conditional expression?
It is a shorter version of traditional if elif case.

Why is it called a ternary operator?
"Adult"      ← value if True
age >=18     ← condition
"Minor"      ← value if False

Three operands.

Therefore it is called a Ternary Operator.

What is the syntax of a conditional expression?
value if condition else value

How is it different from an if...else statement?
It is shorter and works same.

When should you use a conditional expression?
when the conditions are not complex so that can help in less coding and then it can be understandable.

When should you avoid it?
we should avoid it when the conditions are more complex.

Can conditional expressions be nested?
yes.

Which is better for complex logic: conditional expressions or if...elif...else?
if...elif...else
"""

# Practice Questions
# Q1
age = 22
status = "Adult" if age >=18 else "Minor"
print(status) # "Adult"

#Q2
num = 5
result = "Even" if num % 2 == 0 else "Odd"
print(result) # Odd

# Q3 What will be stored in Maximum
a = 15
b = 30

maximum = a if a > b else b
print(maximum)

"""Q4
Rewrite using this conditional expression

if salary >= 50000:
    level = "High"
else:
    level = "Low"

"""
salary = 80000
result = "High" if salary >= 50000 else "Low"
print(result)

# Q5
"""
status = "Online" if logged_in else "Offline"
"""

logged_in = True

if logged_in:
    print("Online")
else:
    print("offline")

# Q6
"""
grade = (
    "A" if marks >= 90
    else "B" if marks >= 80
    else "C" if marks >= 70
    else "D"
)

Ans : - No in multiple condition it is better to use normal traditional if else 

"""

"""
Q7 (Coding)
Ask the user to enter two numbers.
Store the larger number in a variable named maximum using a conditional expression.
Print the result.
"""

a  = int(input("Enter the Number: "))
b = int(input("Enter the Number: "))

maximum = a if a>=b else b
print(maximum)

"""
Q8 (Reasoning)
You're building a backend API.
Which is more readable?

response = "Success" if status == 200 else "Failure"

or 
if status == 200:
    response = "Success"
else:
    response = "Failure"
    
When would you choose each approach?

Ans: - For this specific question if there is only 2 condition then it is ok to use either of them
but if in feature the conditions get more that then we should choose option 2 as it would be easier to
read and understand

"""