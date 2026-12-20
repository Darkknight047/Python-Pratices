"""
===========================================================
                MATCH-CASE (Python 3.10+)
===========================================================

What is match-case?
-------------------
match-case is a control flow statement introduced in Python 3.10.

It compares one expression (variable/value) against multiple fixed values
and executes the matching case.

It is Python's alternative to the Switch statement found in languages
like Java, C#, and JavaScript.

-----------------------------------------------------------
Why was match-case introduced?
-----------------------------------------------------------

When comparing one variable with many fixed values,
writing multiple elif statements becomes lengthy.

Example:

if choice == 1:
    ...
elif choice == 2:
    ...
elif choice == 3:
    ...
elif choice == 4:
    ...

Using match-case:

match choice:
    case 1:
        ...
    case 2:
        ...
    case 3:
        ...
    case 4:
        ...

This improves readability and maintainability.

-----------------------------------------------------------
Syntax
-----------------------------------------------------------

match expression:

    case value1:
        ...

    case value2:
        ...

    case value3:
        ...

    case _:
        ...

-----------------------------------------------------------
How match-case Works
-----------------------------------------------------------

Python first evaluates the expression after 'match'.

Example:

choice = 2

match choice:

    case 1:
        print("Add")

    case 2:
        print("Edit")

    case _:
        print("Invalid")

Working:

Step 1:
Evaluate choice

choice = 2

Step 2:
Compare with case 1
No Match

Step 3:
Compare with case 2
Match Found

Step 4:
Execute case 2 block

Step 5:
Stop checking further cases

Only one matching case executes.

-----------------------------------------------------------
case _
-----------------------------------------------------------

case _ acts like the else block.

It executes when none of the above cases match.

Example:

match status:

    case 200:
        print("Success")

    case 404:
        print("Not Found")

    case _:
        print("Unknown Status")

-----------------------------------------------------------
Matching Multiple Values
-----------------------------------------------------------

Use the | (OR Pattern) operator.

Example:

day = "Saturday"

match day:

    case "Saturday" | "Sunday":
        print("Weekend")

    case _:
        print("Weekday")

-----------------------------------------------------------
When to Use match-case
-----------------------------------------------------------

Use match-case when:

✓ Comparing one variable
✓ Comparing against fixed values
✓ Creating menus
✓ HTTP status codes
✓ User roles
✓ Commands
✓ API actions

Examples:

match role:
    case "admin":
    case "user"
    case "guest"

-----------------------------------------------------------
When NOT to Use match-case
-----------------------------------------------------------

Do NOT use match-case for:

✗ Range comparisons

marks >= 90

✗ Mathematical conditions

salary > 50000

✗ Logical operators

and
or
not

Use if...elif...else for these situations.

-----------------------------------------------------------
match-case vs if...elif...else
-----------------------------------------------------------

Use if...elif...else when:

• Checking ranges
• Using comparison operators
• Using logical operators
• Multiple conditions

Example:

if marks >= 90:
    ...

elif marks >= 75:
    ...

------------------------------------

Use match-case when:

• Comparing one variable
• Fixed values
• Menu-driven programs
• API actions
• Status codes

Example:

match action:

    case "create":
        ...

    case "update":
        ...

    case "delete":
        ...

-----------------------------------------------------------
Real-World Examples
-----------------------------------------------------------

1. ATM Menu

match choice:

    case 1:
        print("Balance")

    case 2:
        print("Withdraw")

2. User Role

match role:

    case "admin":
        print("Admin Access")

    case "manager":
        print("Manager Access")

3. REST API

match action:

    case "create":
        ...

    case "update":
        ...

    case "delete":
        ...

4. HTTP Status Code

match status:

    case 200:
        print("OK")

    case 404:
        print("Not Found")

-----------------------------------------------------------
Common Mistakes
-----------------------------------------------------------

❌ Using match-case for ranges

match marks:
    case marks >= 90

✔ Use if...elif...else instead.

------------------------------------

❌ Forgetting case keyword

match day:

    1:

✔ Correct

case 1:

------------------------------------

❌ Using and/or for multiple values

✔ Correct

case "Saturday" | "Sunday":

-----------------------------------------------------------
Interview Questions
-----------------------------------------------------------

1. What is match-case?

2. Why was match-case introduced?

3. Which Python version introduced match-case?
Answer:
Python 3.10

4. What does case _ mean?

5. Can match-case replace every if...elif...else?

6. When should you use match-case?

7. Can one case match multiple values?

8. What is the difference between match-case and if...elif...else?

-----------------------------------------------------------
Summary
-----------------------------------------------------------

• match-case compares one expression with multiple fixed values.

• Introduced in Python 3.10.

• Improves readability for menu-driven and fixed-value programs.

• case _ works like else.

• Use | to match multiple values.

• Do not use match-case for ranges or complex conditions.

• Use if...elif...else for comparisons and logical conditions.

-----------------------------------------------------------
Important Points
-----------------------------------------------------------

✓ One expression is matched.

✓ First matching case executes.

✓ Remaining cases are skipped.

✓ case _ is optional but recommended.

✓ Best suited for fixed values.

✓ if...elif...else is better for conditions and ranges.

✓ Readability is the main advantage of match-case.

===========================================================
"""