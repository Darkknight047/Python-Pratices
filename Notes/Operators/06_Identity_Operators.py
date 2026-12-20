"""

10. IDENTITY OPERATORS (is, is not)
    =========================================================

## THEORY

Identity operators are used to check whether two variables
refer to the exact same object in memory.

Python provides two identity operators:

1. is
2. is not

Syntax:

object1 is object2

Returns:
True  -> if both variables refer to the same object.
False -> otherwise.

Syntax:

object1 is not object2

Returns:
True  -> if both variables refer to different objects.
False -> otherwise.

---

## WHY DO IDENTITY OPERATORS EXIST?

Python objects have three important properties:

1. Value
2. Data Type
3. Identity

Sometimes we want to know:

"Do these objects have the same value?"

For this Python provides:

==

Sometimes we want to know:

"Are these variables referring to the exact same object?"

For this Python provides:

is

These are completely different questions.

---

## EQUALITY (==) VS IDENTITY (is)

==

• Compares object values.
• Calls the object's **eq**() method internally.
• Used for value comparison.

Example:

a = [1, 2]
b = [1, 2]

print(a == b)

Output:

True

Reason:

Both lists contain the same values.

---

is

• Compares object identity.
• Checks whether both variables point to the same object.
• Does NOT compare values.

Example:

a = [1, 2]
b = [1, 2]

print(a is b)

Output:

False

Reason:

Although values are equal, they are different list objects.

---

## INTERNAL WORKING

Every object created in Python has a unique identity during
its lifetime.

Python internally keeps track of every object's identity.

When Python evaluates:

a is b

Conceptually it performs something similar to:

id(a) == id(b)

Note:

Python does NOT actually replace "is" with id() internally,
but this is a useful mental model for understanding identity.

Example:

a = [1, 2]
b = a

print(id(a))
print(id(b))

Possible Output:

140482623480192
140482623480192

Since both identities are the same:

a is b

returns:

True

---

## MEMORY DIAGRAMS

Example 1

a = [1, 2]
b = [1, 2]

Memory:

a -----> [1,2]

b -----> [1,2]

Two separate objects exist.

Therefore:

a == b

True

a is b

False

---

Example 2

a = [1, 2]
b = a

Memory:

```
      +-----------+
```

a ------->| [1,2]     |
+-----------+
^
|
b ---------------+

Only one object exists.

Therefore:

a == b

True

a is b

True

---

## THE id() FUNCTION

The id() function returns the identity of an object.

Syntax:

id(object)

Example:

a = [1,2]

print(id(a))

Output:

140482623480192

Note:

In CPython, id() is usually the memory address of the object,
but Python does not guarantee this behavior for every
implementation.

Think of id() as an object's unique identity during its lifetime.

---

## is not

"is not" is the opposite of "is".

Example:

a = [1]
b = [1]

print(a is not b)

Output:

True

Reason:

They are different objects.

---

## INTEGER INTERNING (INTEGER CACHING)

Many beginners write:

a = 10
b = 10

print(a is b)

Output:

Usually True

This DOES NOT mean "is" compares values.

The actual reason is:

CPython internally caches (interns) commonly used small
integers (typically from -5 to 256).

Instead of creating multiple identical integer objects,
Python reuses the same object to save memory and improve
performance.

Example:

```
   10
+-------+
|Object |
+-------+
  ^   ^
  |   |
  a   b
```

Both variables refer to the same cached object.

---

## IMPORTANT:

Integer caching is an implementation optimization.

Do NOT rely on it.

Example:

a = 1000
b = 1000

print(a is b)

The result may differ depending on:

• Python implementation
• Python version
• Execution environment
• Compiler optimizations

Always compare numbers using:

==

NOT

is

---

## STRING INTERNING

Python also interns many strings.

Example:

a = "hello"
b = "hello"

print(a is b)

Often returns:

True

Again, this is an optimization.

Do not rely on it.

---

## IMMUTABILITY VS INTERNING

These two concepts are often confused.

Immutability means:

The object's value cannot be changed after creation.

Examples:

int
float
str
tuple
bool

Interning means:

Python may reuse an existing immutable object instead of
creating another identical object.

Important:

Immutability does NOT guarantee that two variables refer to
the same object.

Interning is a separate optimization performed by Python.

---

## WHY "is None" INSTEAD OF "== None"?

None is a singleton object.

Only one None object exists in Python.

Best Practice:

if value is None:

NOT

if value == None:

Reason:

Objects can override == by implementing **eq**().

Identity cannot be overridden.

Using "is None" is safer and is the recommended style (PEP 8).

---

## REAL WORLD EXAMPLES

1. Backend API

def get_user(user_id=None):

```
if user_id is None:
    print("Fetch all users")
```

Checking whether an optional parameter was supplied.

---

2. Database Cache

cached_data = None

if cached_data is None:
print("Load data from database")

---

3. Shared Configuration

config = {"debug": True}

app_config = config

print(app_config is config)

Output:

True

Both variables refer to the same configuration object.

---

## INTERVIEW QUESTIONS

1. What is the difference between == and is?

2. What does id() return?

3. Why does "100 is 100" often return True?

4. What is integer interning?

5. Why should "is None" be preferred over "== None"?

6. What is the difference between immutability and interning?

7. Why should "is" not be used to compare numbers or strings?

---

## SUMMARY

• == compares object values.

• is compares object identity.

• is not checks whether two variables refer to different objects.

• id() returns the identity of an object.

• Small integers and many strings may be interned by Python.

• Interning is an optimization.

• Immutability and interning are different concepts.

• Use == for comparing values.

• Use is only when checking object identity.

• Always use:

if value is None

instead of

if value == None

---

## COMMON MISTAKES

Mistake 1

a = [1,2]
b = [1,2]

print(a is b)

Wrong expectation:

True

Correct:

False

Reason:

Different list objects.

---

Mistake 2

a = 100
b = 100

print(a is b)

Thinking:

"is compares values."

Wrong.

Reason:

Python reused the same integer object.

---

Mistake 3

if value == None:

Better:

if value is None:

---

Mistake 4

Using "is" for comparing numbers, strings or lists.

Wrong:

if a is b:

Correct:

if a == b:

unless you intentionally want to check object identity.

---

## IMPORTANT POINTS

✔ Every Python object has an identity.

✔ "==" compares values.

✔ "is" compares object identity.

✔ id() returns an object's identity.

✔ Lists with the same values are usually different objects.

✔ Assignment creates another reference, not another object.

✔ Small integers and many strings are often interned.

✔ Interning is an optimization, not a language guarantee.

✔ Immutability means an object cannot be modified.

✔ Interning means Python may reuse immutable objects.

✔ Use "is None" and "is not None" when checking for None.

✔ Never use "is" as a substitute for "==" for value comparison.
"""
