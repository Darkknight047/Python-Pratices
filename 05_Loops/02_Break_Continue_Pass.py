"""
===============================================================================
                         LOOP CONTROL STATEMENTS
                     (break, continue and pass)
===============================================================================

Theory
------

While and for loops control how many times a block of code executes.

Sometimes we need more control over the execution of a loop.

Python provides three loop control statements:

1. break
2. continue
3. pass

These statements allow us to change the normal execution flow of loops.

===============================================================================
BREAK STATEMENT
===============================================================================

What is break?
--------------

The break statement immediately terminates the nearest (innermost) loop.

As soon as Python encounters break:

• The current loop stops immediately.
• Python transfers execution to the first statement after the loop.

Syntax
------

while condition:

    if some_condition:
        break

    # Remaining code

-------------------------------------------------------------------------------

Internal Working
----------------

Example:

count = 1

while count <= 5:

    if count == 3:
        break

    print(count)
    count += 1

Execution:

count = 1

↓

Condition True

↓

Print 1

↓

count = 2

↓

Condition True

↓

Print 2

↓

count = 3

↓

break executes

↓

Loop terminates immediately

↓

Program continues after the loop.

Output

1
2

-------------------------------------------------------------------------------

Real World Examples
-------------------

• Login System

Keep asking for password until the correct password is entered.

• ATM PIN Verification

Stop asking for the PIN once the correct PIN is entered.

• Searching

Stop searching once the required item is found.

• Backend APIs

Stop processing once the desired result is obtained.

-------------------------------------------------------------------------------

Important Points
----------------

✓ break immediately exits the current loop.

✓ break only exits the nearest (innermost) loop.

✓ Code written after break inside the same iteration is never executed.

===============================================================================
CONTINUE STATEMENT
===============================================================================

What is continue?
-----------------

The continue statement skips the remaining statements of the current iteration
and immediately starts the next iteration of the loop.

Unlike break, continue does NOT terminate the loop.

Syntax
------

while condition:

    if some_condition:
        continue

    # Remaining code

-------------------------------------------------------------------------------

Internal Working
----------------

Example:

count = 0

while count < 5:

    count += 1

    if count == 3:
        continue

    print(count)

Execution

count = 1

↓

Print 1

↓

count = 2

↓

Print 2

↓

count = 3

↓

continue executes

↓

print(count) is skipped

↓

Next iteration starts

↓

count = 4

↓

Print 4

↓

count = 5

↓

Print 5

Output

1
2
4
5

-------------------------------------------------------------------------------

Real World Examples
-------------------

• Skip inactive users while processing user accounts.

• Ignore invalid records while importing data.

• Skip cancelled orders during processing.

• Ignore empty rows while reading files.

-------------------------------------------------------------------------------

Important Points
----------------

✓ continue skips only the current iteration.

✓ The loop itself continues running.

✓ Always update the loop variable before continue if required.

Otherwise an infinite loop may occur.

Example

count = 0

while count < 5:

    if count == 2:
        continue

    count += 1

Here count never changes after becoming 2.

Result:

Infinite Loop.

===============================================================================
PASS STATEMENT
===============================================================================

What is pass?
-------------

The pass statement is a placeholder.

It does absolutely nothing.

Python executes it and moves to the next statement.

Why do we need pass?
--------------------

Python does not allow empty code blocks.

If a block is required syntactically but no implementation is written yet,
we use pass.

Example

if age >= 18:
    pass

print("Program Continues")

Output

Program Continues

-------------------------------------------------------------------------------

Real World Examples
-------------------

• Creating an empty function to implement later.

def calculate_salary():
    pass

------------------------------------------------------------

• Creating an empty class.

class Student:
    pass

------------------------------------------------------------

• Writing program structure before implementing logic.

if user_logged_in:
    pass

-------------------------------------------------------------------------------

Important Points
----------------

✓ pass performs no operation.

✓ It is used only as a placeholder.

✓ It prevents IndentationError caused by empty blocks.

===============================================================================
Difference Between break, continue and pass
===============================================================================

break
-----

• Stops the nearest loop immediately.
• Execution moves to the first statement after the loop.

continue
--------

• Skips the current iteration.
• Starts the next iteration.

pass
----

• Does nothing.
• Used as a placeholder.

===============================================================================
Comparison Table
===============================================================================

Statement      Purpose

break          Exit the nearest loop completely.

continue       Skip the current iteration and continue the loop.

pass           Placeholder; performs no action.

===============================================================================
Examples
===============================================================================

Example 1 - break

count = 1

while count <= 5:

    if count == 4:
        break

    print(count)

    count += 1

Output

1
2
3

------------------------------------------------------------

Example 2 - continue

count = 0

while count < 5:

    count += 1

    if count == 3:
        continue

    print(count)

Output

1
2
4
5

------------------------------------------------------------

Example 3 - pass

age = 18

if age >= 18:
    pass

print("Eligible")

Output

Eligible

===============================================================================
Interview Questions
===============================================================================

1. What is the purpose of break?

break immediately terminates the nearest loop.

------------------------------------------------------------

2. What is the purpose of continue?

continue skips the remaining statements of the current iteration and starts the
next iteration.

------------------------------------------------------------

3. What is the purpose of pass?

pass acts as a placeholder and performs no action.

------------------------------------------------------------

4. What is the difference between break and continue?

break exits the loop completely.

continue skips only the current iteration.

------------------------------------------------------------

5. Does break stop all nested loops?

No.

It only stops the nearest (innermost) loop.

------------------------------------------------------------

6. Can continue create an infinite loop?

Yes.

If the loop variable is never updated because continue skips the update.

------------------------------------------------------------

7. Why does Python provide pass?

Because Python does not allow empty code blocks.

===============================================================================
Common Mistakes
===============================================================================

❌ Forgetting to update the loop variable before continue.

Result:

Infinite Loop.

------------------------------------------------------------

❌ Assuming break exits every nested loop.

It only exits the nearest loop.

------------------------------------------------------------

❌ Thinking pass skips an iteration.

It does not.

pass simply does nothing.

===============================================================================
Summary
===============================================================================

• break immediately terminates the nearest loop.

• continue skips the current iteration and starts the next iteration.

• pass is a placeholder that performs no action.

• break exits a loop.

• continue skips work inside a loop.

• pass keeps the program syntactically correct until code is implemented.

===============================================================================

"""