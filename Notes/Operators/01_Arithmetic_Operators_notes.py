"""
==========================================================
                ARITHMETIC OPERATORS IN PYTHON
==========================================================

What are Arithmetic 03_Operators?

Arithmetic operators are symbols used to perform mathematical
operations on numbers.

Python supports the following arithmetic operators:

+   Addition
-   Subtraction
*   Multiplication
/   Division
//  Floor Division
%   Modulus (Remainder)
**  Exponent (Power)

These operators are heavily used in:
- Calculations
- APIs
- Data Analysis
- AI/ML
- Finance Applications
- Pagination
- Games
"""

# ==========================================================
# 1. Addition (+)
# ==========================================================

"""
The + operator adds two numbers together.
"""

a = 10
b = 20

print(a + b)

# Output:
# 30

"""
The + operator can also concatenate (join) strings.
"""

first_name = "Shivam"
last_name = " Kumar"

print(first_name + last_name)

# Output:
# Shivam Kumar


# ==========================================================
# 2. Subtraction (-)
# ==========================================================

"""
The - operator subtracts one number from another.
"""

a = 20
b = 5

print(a - b)

# Output:
# 15


# ==========================================================
# 3. Multiplication (*)
# ==========================================================

"""
The * operator multiplies two numbers.
"""

a = 8
b = 5

print(a * b)

# Output:
# 40

"""
The * operator can also repeat strings.
"""

print("Python " * 3)

# Output:
# Python Python Python


# ==========================================================
# 4. Division (/)
# ==========================================================

"""
The / operator performs normal division.

IMPORTANT:
The division operator ALWAYS returns a float,
even if the answer is a whole number.

This is done to keep Python's behaviour consistent,
because division can produce decimal values.
"""

print(20 / 4)

# Output:
# 5.0

print(type(20 / 4))

# Output:
# <class 'float'>


"""
Another example
"""

print(10 / 3)

# Output:
# 3.3333333333333335


# ==========================================================
# 5. Floor Division (//)
# ==========================================================

"""
The // operator performs floor division.

It returns the floor (largest integer less than or equal to
the result).

For positive numbers, it looks like the decimal part is removed.

Example:
10 // 3

10 / 3 = 3.333...

Floor = 3
"""

print(10 // 3)

# Output:
# 3


print(15 // 2)

# Output:
# 7


"""
Important Note:

Many beginners think floor division simply removes
the decimal.

That is NOT always true.

Example:
"""

print(-7 // 2)

# Output:
# -4

"""
Reason:

-7 / 2 = -3.5

The mathematical floor of -3.5 is -4.
"""


# ==========================================================
# 6. Modulus (%)
# ==========================================================

"""
The modulus operator returns the remainder after division.
"""

print(10 % 3)

# Output:
# 1


print(20 % 4)

# Output:
# 0


"""
Real-world use:

Checking whether a number is even or odd.
"""

number = 18

if number % 2 == 0:
    print("Even Number")
else:
    print("Odd Number")

# Output:
# Even Number


# ==========================================================
# 7. Exponent (**)
# ==========================================================

"""
The ** operator is used to calculate powers.
"""

print(2 ** 3)

# Output:
# 8


print(5 ** 2)

# Output:
# 25


# ==========================================================
# Operator Precedence (BODMAS)
# ==========================================================

"""
Python follows mathematical precedence rules.

Brackets ()
Exponent **
Multiplication and Division (* / // %)
Addition and Subtraction (+ -)

Always remember:
Brackets have the highest priority.
"""

print(2 + 3 * 4)

# Output:
# 14

"""
Reason:

3 * 4 = 12

2 + 12 = 14
"""

print((2 + 3) * 4)

# Output:
# 20

"""
Reason:

(2 + 3) = 5

5 * 4 = 20
"""


# ==========================================================
# Real-World Example
# ==========================================================

"""
Suppose an API returns 10 users per page.
"""

total_users = 105
users_per_page = 10

full_pages = total_users // users_per_page
remaining_users = total_users % users_per_page

print(full_pages)

# Output:
# 10

print(remaining_users)

# Output:
# 5

"""
Explanation:

// is used to calculate the number of complete pages.

% is used to calculate how many users are left
for the last page.
"""


# ==========================================================
# Summary
# ==========================================================

"""
+   -> Addition

-   -> Subtraction

*   -> Multiplication

/   -> Normal Division (Always returns float)

//  -> Floor Division (Returns floor value)

%   -> Returns Remainder

**  -> Power (Exponent)
"""


# ==========================================================
# Interview Notes
# ==========================================================

"""
Q1. Why does / always return a float?

Answer:

Python always returns a float for the division operator (/)
to keep its behaviour consistent because division may
produce decimal values.

Example:

20 / 4 = 5.0

20 / 3 = 6.666...


------------------------------------------------------------

Q2. Difference between / and // ?

/  -> Performs normal division and always returns a float.

// -> Performs floor division and returns the floor
      (largest integer less than or equal to the result).

Example:

10 / 3 = 3.3333333333333335

10 // 3 = 3


------------------------------------------------------------

Q3. What is the modulus operator (%)?

The modulus operator returns the remainder after division.

Example:

10 % 3 = 1

20 % 4 = 0

Common uses:
- Even/Odd checking
- Pagination
- Cyclic operations
"""


# ==========================================================
# Important Points to Remember
# ==========================================================

"""
1. / always returns a float.

2. // returns the mathematical floor.

3. % returns the remainder.

4. ** is used for powers.

5. Python follows BODMAS (operator precedence).

6. Brackets () have the highest priority.

7. + and * also work with strings
   (concatenation and repetition).
"""