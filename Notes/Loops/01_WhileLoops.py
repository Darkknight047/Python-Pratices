"""
===============================================================================
                                WHILE LOOPS
===============================================================================

Theory
------

What is a While Loop?
---------------------

A while loop is a control flow statement that repeatedly executes a block of
code as long as its condition evaluates to True.

Syntax:

while condition:
    # Code to execute

The loop stops automatically when the condition becomes False.

A while loop is useful when the number of iterations is unknown beforehand.

-------------------------------------------------------------------------------

Why do we need While Loops?
---------------------------

Without loops, repetitive tasks would require writing the same code multiple
times.

Example (Without Loop)

print("Hello")
print("Hello")
print("Hello")
print("Hello")
print("Hello")

Instead, we can write:

count = 1

while count <= 5:
    print("Hello")
    count += 1

This makes the code:
- Shorter
- Easier to read
- Easier to maintain
- Less error-prone

-------------------------------------------------------------------------------

Three Essential Parts of a While Loop
-------------------------------------

Every while loop generally has three parts:

1. Initialization

Starting value of the loop variable.

Example:

count = 1

------------------------------------------------------------

2. Condition

Python checks this condition before every iteration.

Example:

while count <= 5:

If the condition is True:
    Execute the loop body.

If the condition is False:
    Exit the loop.

------------------------------------------------------------

3. Update

Changes the loop variable so the condition eventually becomes False.

Example:

count += 1

Without updating the variable, many loops become infinite.

===============================================================================

Internal Working
----------------

Example:

count = 1

while count <= 3:
    print(count)
    count += 1

Execution Flow

Step 1

count = 1

Condition:

1 <= 3

True

Print:

1

Update:

count = 2

--------------------------------

Step 2

Condition:

2 <= 3

True

Print:

2

Update:

count = 3

--------------------------------

Step 3

Condition:

3 <= 3

True

Print:

3

Update:

count = 4

--------------------------------

Step 4

Condition:

4 <= 3

False

Loop terminates.

Python continues with the next statement after the loop.

===============================================================================

Flow of a While Loop
--------------------

Initialization

↓

Check Condition

↓

True ?

↓

Execute Loop Body

↓

Update Variable

↓

Go back and check the condition again.

↓

Condition becomes False

↓

Exit Loop

===============================================================================

Infinite Loop
-------------

An infinite loop occurs when the loop condition never becomes False.

Example:

count = 1

while count <= 5:
    print(count)

Output:

1
1
1
1
...

The program never stops because count is never updated.

Correct version:

count = 1

while count <= 5:
    print(count)
    count += 1

===============================================================================

When the Loop Never Executes
----------------------------

If the condition is False initially, the loop body never executes.

Example:

count = 10

while count < 5:
    print(count)

Output:

(No Output)

Reason:

Python checks the condition first.

10 < 5

False

The loop is skipped completely.

===============================================================================

Examples
--------

Example 1

count = 1

while count <= 5:
    print(count)
    count += 1

Output

1
2
3
4
5

------------------------------------------------------------

Example 2

count = 5

while count > 0:
    print(count)
    count -= 1

Output

5
4
3
2
1

------------------------------------------------------------

Example 3

password = ""

while password != "python":
    password = input("Enter Password: ")

print("Login Successful")

The loop continues until the correct password is entered.

===============================================================================

Real-World Examples
-------------------

1. ATM PIN Verification

Keep asking the user for the PIN until the correct PIN is entered or attempts
are exhausted.

------------------------------------------------------------

2. Login System

Continue asking for username/password until login succeeds.

------------------------------------------------------------

3. File Download

Keep checking whether the download is complete.

------------------------------------------------------------

4. Game Development

Run the game loop until the player quits.

------------------------------------------------------------

5. Backend APIs

Process requests continuously while the server is running.

===============================================================================

Interview Questions
-------------------

1. What is a while loop?

A while loop repeatedly executes a block of code while its condition remains
True.

------------------------------------------------------------

2. Why do we use while loops?

To perform repetitive tasks when the number of iterations is unknown.

------------------------------------------------------------

3. What are the three essential parts of a while loop?

- Initialization
- Condition
- Update

------------------------------------------------------------

4. What causes an infinite loop?

When the condition never becomes False.

Usually because the loop variable is not updated correctly.

------------------------------------------------------------

5. What happens if the condition is False initially?

The loop body never executes.

------------------------------------------------------------

6. What is the difference between an if statement and a while loop?

if:
- Checks the condition once.
- Executes at most once.

while:
- Checks the condition repeatedly.
- Executes multiple times until the condition becomes False.

------------------------------------------------------------

7. When should you use a while loop?

When you don't know in advance how many times the loop should execute.

Examples:
- Login systems
- ATM PIN validation
- User input validation
- Waiting for an event

===============================================================================

Common Mistakes
---------------

❌ Forgetting to update the loop variable.

count = 1

while count <= 5:
    print(count)

Results in an infinite loop.

------------------------------------------------------------

❌ Using the wrong update.

number = 1

while number <= 10:
    number -= 1

The condition always remains True.

------------------------------------------------------------

❌ Wrong initial value.

count = 10

while count <= 5:
    print(count)

The loop never starts.

===============================================================================

Important Points
----------------

✓ A while loop repeats while the condition is True.

✓ Python checks the condition before every iteration.

✓ If the condition is False initially, the loop never executes.

✓ Every while loop should have:
    - Initialization
    - Condition
    - Update

✓ Forgetting the update often creates an infinite loop.

✓ A while loop is preferred when the number of iterations is unknown.

✓ A while loop controls repetition, while an if statement controls decisions.

===============================================================================

Summary
-------

• A while loop repeats code based on a condition.
• The loop executes only while the condition is True.
• Python checks the condition before every iteration.
• The three key parts are:
    1. Initialization
    2. Condition
    3. Update
• Proper updates prevent infinite loops.
• While loops are commonly used for login systems, games, backend services,
  user input validation, and many other repetitive tasks.

===============================================================================
"""