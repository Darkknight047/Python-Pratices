# what is Arithmetic operators in Python.
# Arithmetic Operator in python are used to perform mathematical operations.

# Question 1
# What is the difference between / and //?
# Explain in your own words.
# / performs normal division and always returns a float.
# // performs floor division and returns the floor (largest integer less than or equal to the result).

# Question 2
# Why does / always return a float?
# / returns float because if python returns int sometimes and sometimes float then the output will be
# inconsistent suppose 10 / 2 = 5  and 10/ 3 = 3.333

# Question 3
# predict the output
print(20 / 4) # 5.0
print(type(20 / 4)) # float

# Question 4
print(17 // 5) # 3
print(17 % 5) # 2 returns the remainder

# Question 5
# Write a program that:
# Takes two numbers as input.
# Prints:
# Addition
# Subtraction
# Multiplication
# Division



try :
    num1 = int(input("Enter your First Number : "))
    num2 = int(input("Enter your Second Number : "))
    arithmetic = input("Select the type of Math you want to do : + , - , * , / ")
    if arithmetic == "+":
        print(f" Your Sum of Values is : {num1 + num2}")
    elif arithmetic == "-":
        print(f" Your Subtraction of Values is : {num1 - num2}")
    elif arithmetic == "*":
        print(f" Your Multiplication of Values is : {num1 * num2}")
    elif arithmetic == "/":
        print(f" Your Division of Values is : {num1 / num2}")

except ValueError:
    print(" Select a Valid Math Operator ")

# Question 6
# Write a program to check whether a number is even or odd using %.

num1 = int(input("Enter Your Number to check whether it is Odd or even"))

if num1 % 2 == 0 :
    print(f" Your Even Value is : {num1}")
else:
    print(f" Your Odd Value is : {num1}")

# Question 7
# Without running the code, predict the output:
print(2 + 3 * 4) # 14
print((2 + 3) * 4) # 20

# Question 8
# An e-commerce website has:
# Write Python code to find:
# Number of complete pages.
# Remaining orders.
# Which operators would you use, and why?

total_orders = 257
orders_per_page = 20

print(total_orders // orders_per_page)  # total number of complete pages = 12

print(total_orders % orders_per_page)  # Remaining orders = 17