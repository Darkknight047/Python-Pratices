"""
==========================================================
              ASSIGNMENT OPERATORS IN PYTHON
==========================================================

What are Assignment 03_Operators?

Assignment operators are operators used to assign an object
to a variable or update the value of an existing variable.

Python provides two types of assignment operators:

1. Simple Assignment Operator
2. Compound Assignment 03_Operators

Assignment operators are used in almost every Python program
because variables need to store and update values.

Real-world uses:

- Updating bank balances
- Updating shopping cart totals
- Updating scores in games
- Updating inventory
- Updating counters in loops
- Updating values in APIs
"""

# ==========================================================
# Why do we need Assignment 03_Operators?
# ==========================================================

"""
Without assignment operators, we cannot store data inside variables.

Example:
"""

name = "Shivam"

print(name)

# Output:
# Shivam


"""
Assignment operators also make updating values easier.

Instead of writing:

salary = salary + 5000

Python allows us to write:

salary += 5000

Both produce the same result.
"""


# ==========================================================
# Types of Assignment 03_Operators
# ==========================================================

"""
Python provides the following assignment operators.

=      Assignment

+=     Add and Assign

-=     Subtract and Assign

*=     Multiply and Assign

/=     Divide and Assign

//=    Floor Divide and Assign

%=     Modulus and Assign

**=    Power and Assign
"""


# ==========================================================
# 1. Assignment Operator (=)
# ==========================================================

"""
The = operator assigns an object to a variable.

Example:
"""

age = 24

print(age)

# Output:
# 24


"""
Explanation:

The variable 'age' now refers to the integer object 24.
"""


# ==========================================================
# 2. Add and Assign (+=)
# ==========================================================

"""
The += operator adds a value and stores
the updated result back into the same variable.
"""

score = 50

score += 10

print(score)

# Output:
# 60


"""
Internally Python performs:

score = score + 10
"""


# ==========================================================
# 3. Subtract and Assign (-=)
# ==========================================================

balance = 1000

balance -= 250

print(balance)

# Output:
# 750


"""
Equivalent to:

balance = balance - 250
"""


# ==========================================================
# 4. Multiply and Assign (*=)
# ==========================================================

price = 500

price *= 2

print(price)

# Output:
# 1000


"""
Equivalent to:

price = price * 2
"""


# ==========================================================
# 5. Divide and Assign (/=)
# ==========================================================

marks = 100

marks /= 4

print(marks)

# Output:
# 25.0


print(type(marks))

# Output:
# <class 'float'>


"""
Why is the output a float?

Because the / operator in Python always performs
true division, which always returns a float.
"""


# ==========================================================
# 6. Floor Divide and Assign (//=)
# ==========================================================

number = 27

number //= 4

print(number)

# Output:
# 6


"""
Internally:

number = number // 4

27 / 4 = 6.75

Floor of 6.75 = 6

Therefore,

27 // 4 = 6
"""


# ==========================================================
# 7. Modulus and Assign (%=)
# ==========================================================

number = 17

number %= 5

print(number)

# Output:
# 2


"""
Internally:

number = number % 5

The modulus operator returns the remainder.
"""


# ==========================================================
# 8. Power and Assign (**=)
# ==========================================================

number = 5

number **= 3

print(number)

# Output:
# 125


"""
Internally:

number = number ** 3

5³ = 125
"""


# ==========================================================
# Strings with Assignment 03_Operators
# ==========================================================

"""
The += operator can also concatenate strings.
"""

name = "Shivam"

name += " Sharma"

print(name)

# Output:
# Shivam Sharma


# ==========================================================
# Lists with Assignment 03_Operators
# ==========================================================

"""
Assignment operators also work with lists.

We'll study lists in detail later.
"""

numbers = [1, 2]

numbers += [3, 4]

print(numbers)

# Output:
# [1, 2, 3, 4]


# ==========================================================
# Difference Between = and +=
# ==========================================================

"""
Suppose x already exists.
"""

x = 10

x = x + 5

print(x)

# Output:
# 15


x = 10

x += 5

print(x)

# Output:
# 15


"""
Explanation:

Both statements produce exactly the same result.

The only difference is that

x += 5

is the shorter and cleaner way of writing

x = x + 5


Important:

If x has NOT been created before, then

x = x + 5

and

x += 5

will BOTH raise a NameError because Python
cannot update a variable that does not exist.
"""


# ==========================================================
# Real World Example
# ==========================================================

"""
Shopping Cart Example
"""

total = 1500

total += 500

print(total)

# Output:
# 2000


"""
Bank Account Example
"""

balance = 10000

balance -= 2500

print(balance)

# Output:
# 7500


# ==========================================================
# Summary
# ==========================================================

"""
=       Assign

+=      Add and Assign

-=      Subtract and Assign

*=      Multiply and Assign

/=      Divide and Assign

//=     Floor Divide and Assign

%=      Modulus and Assign

**=     Power and Assign
"""


# ==========================================================
# Interview Questions
# ==========================================================

"""
Question 1

What is an assignment operator?

Answer:

Assignment operators are used to assign an object
to a variable or update the value of an existing variable.


----------------------------------------------------------

Question 2

Why do we use assignment operators?

Answer:

They allow us to store values in variables and update
existing values in a shorter, cleaner, and more readable way.


----------------------------------------------------------

Question 3

Difference between

x = x + 10

and

x += 10

Answer:

Both produce the same result.

x += 10

is simply the shorter and cleaner form of

x = x + 10


----------------------------------------------------------

Question 4

Why does

x /= 4

return a float?

Answer:

Because the / operator always performs true division,
which always returns a float in Python.


----------------------------------------------------------

Question 5

What is the difference between

/=

and

//=

Answer:

/= performs normal division and returns a float.

//= performs floor division and returns the floor value.
"""


# ==========================================================
# Important Points to Remember
# ==========================================================

"""
1. Assignment operators assign or update variables.

2. +=, -=, *=, /=, etc. are called compound assignment operators.

3. x += 5 is equivalent to x = x + 5.

4. /= always returns a float.

5. //= performs floor division.

6. %= returns the remainder.

7. **= performs exponentiation.

8. Assignment operators make code shorter, cleaner,
   and easier to read.

9. If a variable has not been created yet,
   both x = x + 5 and x += 5 will raise a NameError.
"""