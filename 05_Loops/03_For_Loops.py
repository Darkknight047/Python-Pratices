# Q1 — Predict the output
numbers = [10, 20, 30]

for number in numbers:
    print(number) # 10, 20, 30

# Q2 What will this print?
names = ["Amit", "Rahul", "Priya"]

for name in names:
    print("Hello", name) # Hello Amit, Hello Rahul, Hello Priya

# Q3 — Reasoning
# Why doesn't this loop need something like:
# count += 1
# Because For loop takes its next value automatically in its iterable values

# Q4 What happens here?
numbers = []

for number in numbers:
    print(number)

print("Done")
# Only Done is Printed as an output

"""Q5 What's the difference between:
for number in numbers: and while number <= 10:
In for loops we are taking the number in the numbers list one at a time and in while loop 
we are providing a condition to be met 
"""

"""Q6 — Backend thinking
Suppose your database returns:
users = ["Amit", "Rahul", "Priya"]
you need to send an email to every user.
Would you use for or while?
Explain why, not just which one.

Fr Loop because it will send the email to each user by selecting the each user at a time one by one.
"""

# Q7 — Coding
# Create:
numbers = [5, 10, 15, 20, 25]

for number in  numbers:
    print(number)

# Q8 — Slightly harder
# What will happen here?

numbers = [1, 2, 3]

for number in numbers:
    print(number)
    if number == 2:
        break
# Loop ends once it reaches the number 2