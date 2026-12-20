"""Interview Questions
What is the purpose of break?
The break statement immediately terminates the nearest loop and transfers control to
the first statement after the loop.

What is the purpose of continue?
The continue statement skips the remaining code in the current iteration
and starts the next iteration of the loop.

What is the difference between break and continue?
The difference between break and continue is where break stops the loop and continue stops the
current iteration.

Does break stop all loops or only the nearest loop?
break only terminates the nearest enclosing loop, not all nested loops.

What happens after Python executes break?
Python exits the current loop and continues execution with the first statement after the loop.

What happens after Python executes continue?
Python skips the remaining statements in the current iteration and immediately starts the next iteration.

Why can continue accidentally create an infinite loop?
If the incremental condition is placed after continue then the loop will be infinite
because the value remains the same.
"""

"""
Q1
 What is the difference between break and continue?
 The Difference between break and continue is where break stops the loop and continue stops the
 current iteration.
 """

# Q2
# Predict the output:
count = 1

while count <=5:

    if count == 3:
        break

    print(count)
    count +=1  # 1, 2

# Q3
# Predict the output:
count = 0
while count <5:
    count+=1
    if count == 3:
        continue
    print(count) #1, 2, 4

# Q4
# Why does this become an infinite loop?
count = 0

while count <5:

    if count == 2:
        continue
    count +=1
    print(count)
# Because the same Value is never Incremented after continue meets if conditions

# Q5
# Where does the execution go after break?
# Exist the loop

# Q6
# Where does the execution go after continue?
# Skips the remaining statements of the current iteration, not the condition itself.

# Q7 (Coding)
# Write a program that:
# Prints numbers from 1 to 10.
# Stops completely when it reaches 7.
# (Hint: Use break.)

count = 0

while count <= 10:
    if count ==7:
        break
    print(count)
    count += 1

# Q8 (Coding)
# Write a program that:
# Prints numbers from 1 to 10.
# Skips 5.
# Prints every other number.
# (Hint: Use continue.)

count = 0

while count < 10:

    count +=1
    if count ==5:
        continue
    print(count)