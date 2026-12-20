"""
=========================================================
09. MEMBERSHIP OPERATORS
=========================================================

THEORY
-------

Membership operators are used to check whether an element exists inside a collection.

Python provides two membership operators:

1. in
2. not in

Syntax:

item in collection
item not in collection

These operators return a Boolean value (True or False).

Membership operators work with iterable objects such as:
- Strings
- Lists
- Tuples
- Sets
- Dictionaries

---------------------------------------------------------
INTERNAL WORKING
---------------------------------------------------------

Membership testing depends on the data type.

1. Lists
   - Python checks elements one by one.
   - Stops immediately when a match is found.
   - Time Complexity: O(n)

2. Tuples
   - Same behavior as lists.
   - Time Complexity: O(n)

3. Strings
   - Searches for characters or substrings.
   - Returns True if the substring exists.

4. Dictionaries
   - Membership checks KEYS only.
   - Values are ignored unless .values() is used.
   - Average Time Complexity: O(1)

5. Sets
   - Implemented using hash tables.
   - Python computes the hash of the object and directly checks the corresponding bucket.
   - Average Time Complexity: O(1)

---------------------------------------------------------
EXAMPLES
---------------------------------------------------------

# List

numbers = [10, 20, 30]

print(20 in numbers)        # True
print(50 in numbers)        # False

# Tuple

colors = ("red", "green", "blue")

print("green" in colors)

# String

text = "Python"

print("Py" in text)         # True
print("Java" in text)       # False

# Dictionary

student = {
    "name": "Rahul",
    "age": 24
}

print("name" in student)           # True
print("Rahul" in student)          # False
print("Rahul" in student.values()) # True

# Set

fruits = {"apple", "banana", "mango"}

print("banana" in fruits)

# not in

print(100 not in numbers)

---------------------------------------------------------
REAL WORLD EXAMPLES
---------------------------------------------------------

1. Backend API Validation

required_fields = ["name", "email", "password"]

if "email" in required_fields:
    print("Field exists")

2. User Authentication

roles = ["admin", "manager", "employee"]

if user_role in roles:
    print("Access Granted")

3. Database Column Validation

allowed_columns = ["id", "name", "salary"]

if column in allowed_columns:
    print("Valid Column")

4. Machine Learning

stop_words = {"the", "a", "an"}

if word in stop_words:
    print("Ignore this word")

---------------------------------------------------------
INTERVIEW QUESTIONS
---------------------------------------------------------

1. What are membership operators?

2. Difference between 'in' and 'not in'?

3. Why are sets faster than lists for membership testing?

4. Why do dictionaries check keys instead of values?

5. What is the time complexity of membership testing in:
   - List
   - Tuple
   - Dictionary
   - Set

---------------------------------------------------------
SUMMARY
---------------------------------------------------------

- Membership operators check whether an item exists in a collection.
- 'in' returns True if the item exists.
- 'not in' returns True if the item does not exist.
- Lists and tuples perform linear searches.
- Strings search for characters or substrings.
- Dictionaries check keys by default.
- Sets use hash tables, making membership checks very fast on average.

---------------------------------------------------------
COMMON MISTAKES
---------------------------------------------------------

1.

student = {"name": "Rahul"}

print("Rahul" in student)

False because dictionaries check keys.

2.

print("5" in [5])

False because string "5" is different from integer 5.

3.

print(5 in 12345)

Raises TypeError because integers are not iterable.

---------------------------------------------------------
IMPORTANT POINTS
---------------------------------------------------------

✔ Membership operators always return True or False.

✔ Dictionaries search keys by default.

✔ Use .values() to search dictionary values.

✔ Sets and dictionaries are fast because they use hash tables.

✔ Lists and tuples use linear searching.

✔ Membership testing is heavily used in backend development,
API validation, authentication, SQL input validation, and AI preprocessing.
"""