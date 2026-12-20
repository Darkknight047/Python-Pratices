"""
==========================================================
                 LOGICAL OPERATORS IN PYTHON
==========================================================

What are Logical Operators?

Logical operators are used to combine two or more conditions.

They always return a Boolean value:

True
or
False

Logical operators are one of the most important operators
in Python because almost every decision in a program
depends on them.

They are heavily used in:

• Login Systems
• ATM Machines
• Banking Applications
• APIs
• AI Models
• Authorization Systems
• Backend Development
"""

# ==========================================================
# Why do we need Logical Operators?
# ==========================================================

"""
Sometimes checking only one condition is not enough.

Example:

A user can log in only if:

1. Username is correct
AND
2. Password is correct

Logical operators allow us to combine multiple conditions
into one expression.

Example:

username == "shivam" and password == "python123"

Both conditions must be True for the final result
to become True.
"""

# ==========================================================
# Types of Logical Operators
# ==========================================================

"""
Python provides only three logical operators.

1. and

Returns True only if ALL conditions are True.

------------------------------------------------

2. or

Returns True if AT LEAST ONE condition is True.

------------------------------------------------

3. not

Reverses a Boolean value.

True  -> False

False -> True
"""

# ==========================================================
# AND Operator
# ==========================================================

"""
The 'and' operator returns True only when every condition
is True.
"""

age = 20
has_license = True

print(age >= 18 and has_license)

# Output
# True

"""
Explanation:

age >= 18
↓

True

has_license
↓

True

True and True

↓

True
"""

"""
Truth Table

True  and True   -> True

True  and False  -> False

False and True   -> False

False and False  -> False

Easy Trick

AND is strict.

Everything must be True.
"""

# ==========================================================
# OR Operator
# ==========================================================

"""
The 'or' operator returns True if at least one
condition is True.
"""

is_weekend = False
is_holiday = True

print(is_weekend or is_holiday)

# Output
# True

"""
Truth Table

True  or True   -> True

True  or False  -> True

False or True   -> True

False or False  -> False

Easy Trick

OR is relaxed.

Only one condition needs to be True.
"""

# ==========================================================
# NOT Operator
# ==========================================================

"""
The 'not' operator reverses a Boolean value.
"""

print(not True)

# Output
# False

print(not False)

# Output
# True

"""
Explanation

not True

↓

False

not False

↓

True
"""

# ==========================================================
# Combining Comparison Operators and Logical Operators
# ==========================================================

"""
Logical operators are usually used together with
comparison operators.
"""

age = 22
salary = 50000

print(age >= 18 and salary >= 30000)

# Output
# True

"""
Python first evaluates

age >= 18

↓

True

salary >= 30000

↓

True

Finally

True and True

↓

True
"""

# ==========================================================
# Operator Precedence
# ==========================================================

"""
Python follows the following order while evaluating
logical operators.

1. Parentheses ()

2. not

3. and

4. or
"""

print(not False and (True or False))

# Output
# True

"""
Explanation

Step 1

(True or False)

↓

True

Step 2

not False

↓

True

Step 3

True and True

↓

True
"""

# ==========================================================
# Short-Circuit Evaluation (Very Important)
# ==========================================================

"""
One of Python's smartest optimizations.

Python does NOT always evaluate every condition.

Sometimes Python already knows the final answer,
so it stops immediately.

This is called

Short-Circuit Evaluation.
"""

# Example 1

print(False and (100 / 0))

# Output
# False

"""
Explanation

Python starts from the left.

False and ...

Python immediately knows that for an AND expression,
if the first condition is False,
the entire expression must be False.

Therefore,

Python NEVER executes

100 / 0

No ZeroDivisionError occurs.
"""

# Example 2

print(True or (100 / 0))

# Output
# True

"""
Explanation

Python evaluates

True or ...

Since the first condition is already True,

the complete expression must be True.

Python never executes

100 / 0

Again,

No ZeroDivisionError occurs.
"""

# ==========================================================
# Real World Examples
# ==========================================================

# Login System

username = "shivam"
password = "python123"

print(username == "shivam" and password == "python123")

# Output
# True


# Driving Eligibility

age = 20
has_license = True

print(age >= 18 and has_license)

# Output
# True


# Holiday Check

is_weekend = False
is_holiday = True

print(is_weekend or is_holiday)

# Output
# True


# Website Access

is_banned = False

print(not is_banned)

# Output
# True

# ==========================================================
# Interview Questions
# ==========================================================

"""
Question 1

What are logical operators?

Answer:

Logical operators are used to combine two or more
conditions and always return a Boolean value.


--------------------------------------------------------

Question 2

Why do we need logical operators?

Answer:

We use logical operators when we need to evaluate
multiple conditions together.

Example:

A user can log in only if the username is correct
AND the password is correct.


--------------------------------------------------------

Question 3

Difference between AND and OR.

Answer:

The AND operator returns True only if every condition
is True.

The OR operator returns True if at least one condition
is True.


--------------------------------------------------------

Question 4

What does NOT do?

Answer:

The NOT operator reverses a Boolean value.

True becomes False.

False becomes True.


--------------------------------------------------------

Question 5

What is Short-Circuit Evaluation?

Answer:

Python sometimes stops evaluating an expression
because it already knows the final answer.

Example:

False and (100 / 0)

Python never evaluates 100 / 0 because the first
condition is already False.

Similarly,

True or (100 / 0)

Python never evaluates 100 / 0 because the first
condition is already True.

This behavior is called Short-Circuit Evaluation.
"""

# ==========================================================
# Summary
# ==========================================================

"""
1. Logical operators combine multiple conditions.

2. Python provides three logical operators:

   and
   or
   not

3. AND returns True only if every condition is True.

4. OR returns True if at least one condition is True.

5. NOT reverses a Boolean value.

6. Logical operators always return a Boolean value.

7. Python evaluates logical operators in this order:

   ()
   not
   and
   or

8. Python uses Short-Circuit Evaluation.

   False and ...

   Python stops immediately.

   True or ...

   Python stops immediately.

9. Logical operators are used extensively in:

   • Login Systems
   • Banking Applications
   • APIs
   • Backend Development
   • AI Applications
   • Authorization Systems
"""
