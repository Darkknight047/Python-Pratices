"""
===========================================================
        CHAPTER 03 - NUMERIC DATA TYPES
===========================================================

Topics Covered

1. Integer (int)
2. Float
3. Complex
4. Arithmetic 03_Operators
5. Comparison 03_Operators
6. Assignment 03_Operators
7. Type Conversion
8. Important Interview Questions
9. Practice Questions

===========================================================



===========================================================
1. INTEGER (int)
===========================================================

Definition

An integer is a whole number without a decimal point.

Examples

10
-20
0
999999

Characteristics

• Immutable
• Unlimited size (limited only by available memory)
• Supports arithmetic operations

Examples

Are Integers Mutable?

No.

Integers are immutable.

This means they cannot be changed after they are created.

Let's prove it.

a = 10

print(id(a))

a = 20

print(id(a))

Example Output:

14073482984

14073483120

Notice the IDs changed.

Why?

Because Python did not modify the object 10.

Instead:

10 already existed (or was created).
20 already existed (or was created).
The variable a now refers to the object 20.

Memory:

Initially:

a
│
▼
10

Later:

10        20
          ▲
          │
          a

The object 10 did not change.


"""

a = 10

print(type(a))

# Output
# <class 'int'>

# You can see below the example output where we can see that the python does not updated the object
# instead it created the new object and now the variable is refering to the newly created object, This is
# the example of Integers are immutable.
a = 10
print(id(a))  # 140721157702856
a = 20
print(id(a))  # 140721157703176

'''
===========================================================
1. Float (float)
===========================================================

What is Float? 
Float is a number that has decimal points.

example :- 
10.5
0.0
-15.25
3.14159

Are Floats Immutable?
Yes.
Floats are also immutable, just like integers.
Example:
'''
a = 10.5
print(id(a)) # 1568327908944
a = 20.5
print(id(a)) # 1568340358928
# The IDs will be different because Python creates
# (or reuses) another float object instead of modifying the existing one.


