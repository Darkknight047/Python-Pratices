"""

11. CONTROL FLOW - IF & IF...ELSE
    =========================================================

## THEORY

By default, Python executes code from top to bottom. This is
called Sequential Execution.

Example:

print("Step 1")
print("Step 2")
print("Step 3")

Output:

Step 1
Step 2
Step 3

However, real-world programs often need to make decisions.

Examples:

* ATM: Check if PIN is correct.
* Login System: Check if password is valid.
* E-commerce: Check if payment is successful.
* API: Check if user is authenticated.

This is where Control Flow comes into play.

---

## WHAT IS CONTROL FLOW?

Control Flow is the order in which a program executes its
statements.

Python can change the normal execution flow using:

• if
• if...else
• if...elif...else
• Loops
• Functions
• Exception Handling

---

## THE IF STATEMENT

The 'if' statement executes a block of code only when the
given condition evaluates to True.

Syntax:

if condition:
statement

Example:

age = 20

if age >= 18:
print("Eligible to Vote")

Output:

Eligible to Vote

If the condition is False, Python skips the entire block.

Example:

age = 15

if age >= 18:
print("Eligible")

Output:

(No Output)

---

## INTERNAL WORKING

Python follows these steps:

1. Evaluate the condition.
2. Convert the result to True or False (if needed).
3. If True:
   Execute the if block.
4. If False:
   Skip the block.
5. Continue executing the remaining program.

Flow:

Condition

```
│
```

┌──┴──┐
│     │
True False
│     │
▼     ▼
Run   Skip
Block Block

---

## INDENTATION

Python uses indentation (usually 4 spaces) to define code
blocks instead of curly braces {}.

Correct:

if age >= 18:
print("Eligible")

Incorrect:

if age >= 18:
print("Eligible")

This raises:

IndentationError

---

## TRUTHY AND FALSY VALUES

The condition inside an if statement does not have to be
explicitly True or False.

Python treats some objects as Truthy and some as Falsy.

Falsy values:

False
0
0.0
''
""
[]
{}
set()
None

Everything else is generally considered Truthy.

Example:

users = []

if users:
print("Users Found")

Since an empty list is Falsy, nothing is printed.

---

## THE ELSE STATEMENT

The 'else' block executes only when the 'if' condition is
False.

Syntax:

if condition:
statement_if_true
else:
statement_if_false

Example:

age = 16

if age >= 18:
print("Adult")
else:
print("Minor")

Output:

Minor

---

## INTERNAL WORKING OF IF...ELSE

Python first evaluates the condition.

If the condition is True:

• Execute the if block.
• Skip the else block.

If the condition is False:

• Skip the if block.
• Execute the else block.

Only ONE block executes.

Flow:

```
         Condition
             │
      ┌──────┴──────┐
      │             │
    True          False
      │             │
      ▼             ▼
  if Block     else Block
      │             │
      └──────┬──────┘
             ▼
       Next Statement
```

---

## REAL-WORLD EXAMPLES

1. Voting Eligibility

age = 20

if age >= 18:
print("Eligible")
else:
print("Not Eligible")

---

2. Login System

password = "admin123"

if password == "admin123":
print("Login Successful")
else:
print("Invalid Password")

---

3. API Authentication

token = ""

if token:
print("Authenticated")
else:
print("Token Missing")

---

4. Database Query

users = []

if users:
print("Users Found")
else:
print("No Users Found")

---

## COMMON MISTAKES

1. Forgetting the colon (:)

Wrong:

if age >= 18
print("Adult")

---

2. Wrong indentation

Wrong:

if age >= 18:
print("Adult")

---

3. Using '=' instead of '=='

Wrong:

if age = 18:

Correct:

if age == 18:

---

4. Comparing boolean values unnecessarily

Less Pythonic:

if is_logged_in == True:

Better:

if is_logged_in:

---

5. Using two opposite if statements

Less Efficient:

if age >= 18:
print("Adult")

if age < 18:
print("Minor")

Better:

if age >= 18:
print("Adult")
else:
print("Minor")

---

## INTERVIEW QUESTIONS

1. What is Control Flow?

2. What is an if statement?

3. What is an else statement?

4. What is the difference between sequential execution and
   conditional execution?

5. Why is indentation important in Python?

6. What are Truthy and Falsy values?

7. Can else exist without if?

8. Does else have a condition?

9. Can both if and else execute together?

10. Why is if...else preferred over two opposite if
    statements?

---

## SUMMARY

• Python executes code sequentially by default.

• Control Flow changes the execution path of a program.

• 'if' executes code only when the condition is True.

• 'else' executes when the if condition is False.

• Only one block (if or else) executes.

• Python uses indentation to define code blocks.

• Conditions may contain Truthy or Falsy objects.

• Empty collections and None are Falsy.

• if...else is cleaner and more efficient than writing two
opposite if statements.

---

## IMPORTANT POINTS

✔ if checks a condition.

✔ else has no condition.

✔ Only one block executes.

✔ Always end if and else with a colon (:).

✔ Use proper indentation (4 spaces).

✔ Conditions can be Boolean expressions or Truthy/Falsy
objects.

✔ Empty list, empty string, empty dictionary, 0, False and
None are Falsy.

✔ Use if...else when exactly one of two paths should execute.

✔ Use 'if variable:' instead of 'if len(variable) > 0:' when
checking whether a collection contains data.
"""
