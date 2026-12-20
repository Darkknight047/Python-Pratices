"""
===========================================================
                CHAPTER 02 - DATA TYPES
===========================================================

WHAT IS A DATA TYPE?

A data type tells Python what kind of object it is working
with and what operations can be performed on that object.

Examples:

10          -> int
10.5        -> float
"Python"    -> str
True        -> bool
[1,2,3]     -> list

-----------------------------------------------------------
WHY DO WE NEED DATA TYPES?
-----------------------------------------------------------
Python needs to know what kind of object it is working with.
Example:

10 + 20

Python performs addition.

"10" + "20"

Python performs string concatenation.

Without data types, Python would not know how to process
the object.

===========================================================
BUILT-IN DATA TYPES
===========================================================

Numeric
-------
int
float
complex

Text
----
str

Boolean
-------
bool

Sequence
--------
list
tuple
range

Mapping
-------
dict

Set
---
set
frozenset

Binary
------
bytes
bytearray
memoryview

===========================================================
VARIABLE vs OBJECT
===========================================================

age = 24

Variable:
age

Object:
24

Data Type:
int

IMPORTANT

A variable is NOT a data type.

A variable stores a reference to an object.

The object has the data type.

Memory Representation

age
 │
 ▼
24 (Integer Object)

===========================================================
type() FUNCTION
===========================================================

type() returns the exact type of an object.

Example
"""

age = 24

print(type(age))

# Output
# <class 'int'>


"""
-----------------------------------------------------------
Another Example
-----------------------------------------------------------
"""

salary = 25000.50

print(type(salary))

# Output
# <class 'float'>


"""
-----------------------------------------------------------
String Example
-----------------------------------------------------------
"""

name = "Shivam"

print(type(name))

# Output
# <class 'str'>


"""
-----------------------------------------------------------
Boolean Example
-----------------------------------------------------------
"""

is_logged_in = True

print(type(is_logged_in))

# Output
# <class 'bool'>


"""
===========================================================
isinstance() FUNCTION
===========================================================

Definition

isinstance() checks whether an object belongs to a
particular class (data type).

Syntax

isinstance(object, class)

It returns either

True
False
"""

print(isinstance(10, int))

# Output
# True

print(isinstance(10.5, float))

# Output
# True

print(isinstance("Python", str))

# Output
# True

print(isinstance([1,2], list))

# Output
# True

print(isinstance((1,2), tuple))

# Output
# True

print(isinstance({1,2}, set))

# Output
# True


"""
===========================================================
type() vs isinstance()
===========================================================

type()

Returns the exact type of the object.

Example
"""

print(type(True))

# Output
# <class 'bool'>


"""
isinstance()

Checks whether an object belongs to a particular class.

It also considers inheritance.
"""

print(isinstance(True, bool))

# Output
# True

print(isinstance(True, int))

# Output
# True


"""
===========================================================
IMPORTANT CONCEPT

True is NOT an integer.

True is a BOOLEAN object.

However,

In Python,

bool inherits from int.

Therefore

isinstance(True, int)

returns True.

During arithmetic operations,

True behaves like 1

False behaves like 0

Examples
"""

print(True + 10)

# Output
# 11

print(False + 10)

# Output
# 10


"""
===========================================================
INTERVIEW QUESTION

Why does this return False?
"""

print(type(True) == int)

# Output
# False

"""
Explanation

type(True)

returns

<class 'bool'>

Python compares

bool == int

which is False.

===========================================================
Another Interview Question
===========================================================
"""

print(isinstance(True, int))

# Output
# True

"""
Explanation

True is a bool object.

The bool class inherits from int.

Since isinstance() checks inheritance,

it returns True.

===========================================================
SUMMARY
===========================================================

✔ Data Type tells Python what kind of object it is.

✔ Variable stores a reference to an object.

✔ Object has the data type.

✔ type() returns the exact type.

✔ isinstance() checks whether an object belongs to
  a particular class.

✔ bool inherits from int.

✔ During arithmetic

True  -> 1

False -> 0

===========================================================
Things to Remember

type() == Exact Type

isinstance() == Checks Type + Inheritance

===========================================================

"""