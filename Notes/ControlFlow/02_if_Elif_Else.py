"""

12. CONTROL FLOW - IF...ELIF...ELSE
    =========================================================

## THEORY

The 'if...elif...else' statement is used when there are
multiple possible conditions and only one block of code
should execute.

'elif' stands for "else if".

Python checks each condition from top to bottom.

As soon as one condition evaluates to True, Python executes
that block and skips the remaining elif and else blocks.

---

## WHY DO WE NEED ELIF?

An 'if...else' statement handles only two possibilities:

• True
• False

However, many real-world problems have multiple outcomes.

Examples:

• Student Grades
• User Roles
• Payment Status
• HTTP Status Codes
• Tax Slabs
• Age Categories

For these situations, Python provides 'elif'.

---

## SYNTAX

if condition1:
statement

elif condition2:
statement

elif condition3:
statement

else:
statement

Notes:

• The program starts with one 'if'.
• There can be zero, one, or many 'elif' statements.
• 'else' is optional.
• 'else' must always come last.

---

## INTERNAL WORKING

Python evaluates conditions one by one from top to bottom.

Step 1:
Evaluate the 'if' condition.

If True:
Execute the block.
Stop checking remaining conditions.

If False:
Move to the next 'elif'.

Repeat until:

• A condition becomes True, or
• No condition matches.

If none of the conditions are True:

Execute the 'else' block (if present).

---

## FLOW OF EXECUTION

```
      Condition 1
           │
    ┌──────┴──────┐
    │             │
  True          False
    │             │
    ▼             ▼
```

Execute Block   Condition 2
│
┌──────┴──────┐
│             │
True          False
│             │
▼             ▼
Execute Block   Next elif

If none of the conditions are True,
Python executes the else block.

---

## ORDER OF CONDITIONS

The order of conditions is very important.

Python stops checking as soon as it finds the first True
condition.

Incorrect:

marks = 95

if marks >= 50:
print("Pass")

elif marks >= 90:
print("Grade A")

Output:

Pass

Python never reaches the second condition.

Correct:

if marks >= 90:
print("Grade A")

elif marks >= 50:
print("Pass")

Output:

Grade A

Always place more specific conditions before more general
conditions.

---

## MULTIPLE IF vs IF...ELIF...ELSE

Multiple if statements:

if x > 0:
print("Positive")

if x > 5:
print("Greater than 5")

If x = 10

Output:

Positive
Greater than 5

Both conditions are checked because they are independent.

---

if...elif...else:

if x > 0:
print("Positive")

elif x > 5:
print("Greater than 5")

If x = 10

Output:

Positive

Python stops after the first True condition.

Use multiple 'if' statements when more than one condition
may need to execute.

Use 'if...elif...else' when only one outcome should occur.

---

## REAL-WORLD EXAMPLES

1. Student Grade

marks = 82

if marks >= 90:
print("Grade A")

elif marks >= 75:
print("Grade B")

elif marks >= 50:
print("Grade C")

else:
print("Fail")

---

2. User Role

role = "manager"

if role == "admin":
print("Full Access")

elif role == "manager":
print("Limited Access")

elif role == "employee":
print("Basic Access")

else:
print("Access Denied")

---

3. Payment Status

status = "Pending"

if status == "Success":
print("Payment Successful")

elif status == "Pending":
print("Payment is Processing")

elif status == "Failed":
print("Payment Failed")

else:
print("Payment Cancelled")

---

4. HTTP Response

status_code = 404

if status_code == 200:
print("Success")

elif status_code == 401:
print("Unauthorized")

elif status_code == 404:
print("Not Found")

else:
print("Unknown Error")

---

## COMMON MISTAKES

1. Incorrect order of conditions.

Always place the most specific condition first.

---

2. Using multiple 'if' statements when only one result
   should be produced.

---

3. Writing 'else' before 'elif'.

This causes a SyntaxError.

---

4. Forgetting indentation.

Python uses indentation to define blocks.

---

## INTERVIEW QUESTIONS

1. What is 'elif'?

2. Why do we need 'elif'?

3. Can there be multiple 'elif' statements?

4. Can 'elif' exist without 'if'?

5. Does Python evaluate every 'elif' condition?

6. Why does the order of conditions matter?

7. What is the difference between multiple 'if'
   statements and an 'if...elif...else' chain?

---

## SUMMARY

• 'elif' stands for "else if".

• It is used when there are multiple conditions.

• Python evaluates conditions from top to bottom.

• Python stops checking as soon as one condition becomes
True.

• Only one block executes in an 'if...elif...else' chain.

• The order of conditions is important.

• Place more specific conditions before more general ones.

• Use multiple 'if' statements only when more than one
condition should execute.

---

## IMPORTANT POINTS

✔ Every 'elif' must follow an 'if'.

✔ There can be multiple 'elif' statements.

✔ 'else' is optional.

✔ 'else' must always be the last block.

✔ Python evaluates conditions sequentially.

✔ Once a condition is True, the remaining 'elif' and
'else' blocks are skipped.

✔ The order of conditions directly affects the output.

✔ Use 'if...elif...else' when only one result should be
produced.
"""
