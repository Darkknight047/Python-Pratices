"""
---------------------------------------------------------
WHAT IS A VARIABLE?
---------------------------------------------------------

A variable is a named reference used to store a value in memory.

Think of it as a labeled box.

Example:

        +------------+
name -->| "Tushal"   |
        +------------+

'name' is the variable name.

"Tushal" is the value stored in it.

Whenever we use the variable 'name',
Python gives us the stored value.

---------------------------------------------------------
WHY DO WE USE VARIABLES?
---------------------------------------------------------

Suppose we want to print our name.

Without 01_Variables

print("Tushal")
print("Tushal")
print("Tushal")

Now imagine our name changes.

We must change it everywhere.

With 01_Variables

name = "Tushal"

print(name)
print(name)
print(name)

Only one line needs to be changed.

This makes programs

✔ Easy to Read
✔ Easy to Modify
✔ Easy to Maintain

---------------------------------------------------------
CREATING A VARIABLE
---------------------------------------------------------
"""

name = "Tushal"

print(name)

"""
OUTPUT
------
Tushal

Explanation

Variable Name = name

Stored Value = "Tushal"

print(name)

Python replaces 'name'
with its stored value.

"""

# ------------------------------------------------------

age = 24

print(age)

"""
OUTPUT
------
24

Explanation

Python stores integer 24 inside age.

print(age)

prints

24

"""

# ------------------------------------------------------

salary = 25000

print(salary)

"""
OUTPUT
------
25000
"""

# ---------------------------------------------------------
# VARIABLES CAN CHANGE
# ---------------------------------------------------------

salary = 25000

print(salary)

salary = 35000

print(salary)

"""
OUTPUT
------

25000
35000

Explanation

Initially

salary = 25000

Later

salary = 35000

Python updates the variable.

"""

# ---------------------------------------------------------
# MULTIPLE VARIABLES
# ---------------------------------------------------------

name = "Tushal"

age = 24

city = "Mumbai"

salary = 25000

print(name)

print(age)

print(city)

print(salary)

"""
OUTPUT
------

Tushal

24

Mumbai

25000

"""

# ---------------------------------------------------------
# PRINTING MULTIPLE VARIABLES
# ---------------------------------------------------------

name = "Tushal"

age = 24

print(name, age)

"""
OUTPUT
------

Tushal 24

"""

# ---------------------------------------------------------
# USING F-STRING
# ---------------------------------------------------------

name = "Tushal"

age = 24

salary = 25000

print(f"My name is {name}. I am {age} years old and earn ₹{salary}.")

"""
OUTPUT
------

My name is Tushal. I am 24 years old and earn ₹25000.

"""

# ---------------------------------------------------------
# VARIABLE REASSIGNMENT
# ---------------------------------------------------------

x = 10

print(x)

x = 20

print(x)

"""
OUTPUT
------

10

20

Explanation

First

x points to 10

Later

x points to 20

The old value is replaced.

"""

# ---------------------------------------------------------
# COPYING VARIABLES
# ---------------------------------------------------------

x = 10

y = x

print(x)

print(y)

"""
OUTPUT
------

10

10

"""

# ---------------------------------------------------------

x = 10

y = x

x = 20

print(x)

print(y)

"""
OUTPUT
------

20

10

Explanation

Initially

x = 10

Then

y = x

Both contain the value 10.

Later

x becomes 20.

Only x changes.

y still contains 10.

"""

# ---------------------------------------------------------
# VARIABLE NAMING RULES
# ---------------------------------------------------------

"""
Valid Variable Names

name

student_name

student1

salary2026

_age

---------------------------------------------------------

Invalid Variable Names

2name

student name

salary@

my-name

---------------------------------------------------------

Rules

✔ Can contain letters

✔ Can contain numbers

✔ Can contain underscore (_)

❌ Cannot start with numbers

❌ Cannot contain spaces

❌ Cannot contain special characters

❌ Cannot use Python keywords

"""

# ---------------------------------------------------------
# GOOD VARIABLE NAMES
# ---------------------------------------------------------

monthly_salary = 25000

employee_name = "Tushal"

years_of_experience = 2

"""
Good variable names make code readable.

Avoid

a = 25000

b = "Tushal"

"""

# ---------------------------------------------------------
# COMMON MISTAKES
# ---------------------------------------------------------

# Wrong

# name = Tushal

# Correct

name = "Tushal"

"""
Reason

Strings must be inside quotes.

"""

# ---------------------------------------------------------

# Wrong

# print(age)

# age = 24

# Correct

age = 24

print(age)

"""
Reason

Variable must exist before using it.

"""

# ---------------------------------------------------------
# INTERVIEW QUESTIONS
# ---------------------------------------------------------

"""
1. What is a variable?

Answer

A variable is a named reference used to store values
that can be accessed and modified during program execution.

---------------------------------------------------------

2. Why do we use variables?

To store, reuse and modify values easily.

---------------------------------------------------------

3. Can variables change?

Yes.

This is called Variable Reassignment.

---------------------------------------------------------

4. Difference

age = 24

age = "24"

24 → Integer

"24" → String

---------------------------------------------------------

5. Can a variable start with a number?

No.

2age ❌

age2 ✅

"""

# ---------------------------------------------------------
# END OF CHAPTER
# ---------------------------------------------------------