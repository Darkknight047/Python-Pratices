"""
==============================================================
1. WHAT IS AN OBJECT?
==============================================================

Everything in Python is an object.

Examples:

10              -> Integer Object

3.14            -> Float Object

"Hello"         -> String Object

[1,2,3]         -> List Object

True            -> Boolean Object


==============================================================
2. WHAT IS A VARIABLE?
==============================================================

Many beginners think:

a = 10

Variable
   │
   ▼
  10

This is only a simplified explanation.


==============================================================
3. WHAT ACTUALLY HAPPENS?
==============================================================

When Python executes

a = 10

it performs TWO steps.

Step 1

Python creates an Integer Object.

        +------+
        |  10  |
        +------+

Step 2

The variable 'a' stores a REFERENCE (or address)
to that object.

            +------+
a --------->|  10  |
            +------+

IMPORTANT

01_Variables DO NOT store values directly.

01_Variables store references to objects.

Think of a variable like a home address.

Your friend's name is not the house.

It simply tells you WHERE the house is.


==============================================================
4. REASSIGNMENT
==============================================================

Example

a = 10

Memory

a ---------> 10

Now

a = 20

Python creates another object.

20

and changes the reference.

Before

a ---------> 10

After

a ---------> 20

The variable changes what it refers to.

Python DOES NOT change

10

into

20.


==============================================================
5. TWO VARIABLES CAN REFER TO ONE OBJECT
==============================================================

Example

a = 10

b = a

Memory

             +------+
a ---------->| 10   |
             ^
             |
b -----------+

Both variables point to the SAME object.

Therefore

print(a)

Output

10

print(b)

Output

10


==============================================================
6. REASSIGNING ONE VARIABLE
==============================================================

Example

a = 10

b = a

a = 20

Memory

Before

             +------+
a ---------->| 10   |
             ^
             |
b -----------+

After

a ----------> 20

b ----------> 10

Only 'a' changed.

'b' still refers to the old object.


==============================================================
7. id() FUNCTION
==============================================================

Syntax

id(variable)

Purpose

Returns the identity of the object.

Example

a = 10

print(id(a))

Example Output

140391245613328

Your number WILL be different.

Do not compare the numbers.

Instead compare whether TWO variables
have the SAME id.

Example

a = 10

b = a

print(id(a))

print(id(b))

Output

140391245613328

140391245613328

Same id

↓

Same object.


==============================================================
8. MUTABLE OBJECTS
==============================================================

Meaning

These objects CAN be modified after creation.

Examples

List

Dictionary

Set


==============================================================
9. IMMUTABLE OBJECTS
==============================================================

Meaning

Cannot be changed after creation.

Examples

Integer

Float

String

Tuple

Boolean


==============================================================
10. WHY IS THIS IMPORTANT?
==============================================================

Suppose

a = [1,2,3]

b = a

Memory

               +-------------+
a ------------>| [1,2,3]     |
               ^
               |
b -------------+

Now

b.append(4)

Python changes the SAME list.

Memory becomes

               +---------------+
a ------------>| [1,2,3,4]     |
               ^
               |
b -------------+

Therefore

print(a)

Output

[1,2,3,4]

print(b)

Output

[1,2,3,4]

This surprises many beginners.

The reason is

There is only ONE list object.

Both variables refer to it.


==============================================================
11. == VS is
==============================================================

==

Checks VALUE equality.

Example

a = [1,2]

b = [1,2]

print(a == b)

Output

True

Because

Both contain the same values.


--------------------------------------------

is

Checks OBJECT identity.

Example

a = [1,2]

b = [1,2]

print(a is b)

Output

False

Reason

Different list objects.


==============================================================
12. EXAMPLE
==============================================================

a = [1,2]

b = a

print(a == b)

Output

True

print(a is b)

Output

True

Reason

Same values

AND

Same object.


==============================================================
13. INTERVIEW QUESTIONS
==============================================================

Q1. What does a variable store?

Answer

A variable stores a reference to an object,
not the actual value.


--------------------------------------------

Q2. What does id() return?

Answer

It returns the identity of the object.


--------------------------------------------

Q3. Difference between == and is?

==

Compares values.

is

Compares object identity.


--------------------------------------------

Q4. Can two variables refer to one object?

Answer

Yes.

Example

a = [1,2]

b = a


==============================================================
14. copy() METHOD
==============================================================

The copy() method creates a NEW object with the same values.

Syntax

new_variable = old_variable.copy()


--------------------------------------------------------------
WHY DO WE NEED copy()?
--------------------------------------------------------------

Suppose we have:

a = [10, 20]

b = a

Memory

             +----------------+
a ---------->|   [10, 20]     |
             +----------------+
                 ^
                 |
b ----------------+

There is only ONE list object.

Both variables refer to the SAME object.

Now if we modify b,

b.append(30)

Memory becomes

             +--------------------+
a ---------->| [10, 20, 30]       |
             +--------------------+
                 ^
                 |
b ----------------+

Output

print(a)

[10, 20, 30]

print(b)

[10, 20, 30]

Reason

Both variables point to the SAME list object.


--------------------------------------------------------------
USING copy()
--------------------------------------------------------------

Example

a = [10, 20]

b = a.copy()

Memory

             +----------------+
a ---------->|   [10, 20]     |
             +----------------+

             +----------------+
b ---------->|   [10, 20]     |
             +----------------+

Now there are TWO separate list objects.

Both contain the same values.

But they are completely independent.


--------------------------------------------------------------
MODIFYING THE COPIED LIST
--------------------------------------------------------------

Example

a = [10, 20]

b = a.copy()

b.append(30)

Memory

             +----------------+
a ---------->|   [10, 20]     |
             +----------------+

             +--------------------+
b ---------->| [10, 20, 30]       |
             +--------------------+

Output

print(a)

[10, 20]

print(b)

[10, 20, 30]

Reason

Only b's list was modified.

a still refers to its own list.


--------------------------------------------------------------
copy() VS ASSIGNMENT
--------------------------------------------------------------

Assignment

a = [1,2]

b = a

Result

One object

Two references

Changing one changes both.


--------------------------------------------

Copy

a = [1,2]

b = a.copy()

Result

Two different objects

Changing one DOES NOT affect the other.


==============================================================
INTERVIEW QUESTION
==============================================================

Question

What is the difference between

b = a

and

b = a.copy()

Answer

b = a

Copies the reference.

Both variables refer to the SAME object.


b = a.copy()

Creates a NEW object with the same values.

Both variables become independent.


==============================================================
IMPORTANT POINTS
==============================================================

✓ copy() creates a new object.

✓ Both objects initially contain the same values.

✓ Changes in one object do not affect the other.

✓ copy() is mainly used with mutable objects like lists,
  dictionaries and sets.

✓ copy() is also called a shallow copy.
  (We will study shallow copy and deep copy later.)

==============================================================
14. SUMMARY
==============================================================

✓ Everything in Python is an object.

✓ 01_Variables store references.

✓ Two variables can point to one object.

✓ id() returns object identity.

✓ Mutable objects can change.

✓ Immutable objects cannot change.

✓ == compares values.

✓ is compares object identity.

==============================================================
END OF NOTES
==============================================================
"""