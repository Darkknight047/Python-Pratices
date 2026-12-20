"""
# FOR LOOP AND RANGE() — PYTHON NOTES

# Theory

## What is a `for` loop?

A `for` loop is used to **iterate over an iterable one item at a time**.

Syntax:

```python
for variable in iterable:
    # code
```

Example:

```python
numbers = [10, 20, 30]

for number in numbers:
    print(number)
```

Output:

```text
10
20
30
```

The loop takes each item from `numbers`, assigns it to `number`, and executes the loop body.

---

## What is an Iterable?

An iterable is an object that Python can go through **one element at a time**.

Examples:

```python
[1, 2, 3]
"Python"
(10, 20, 30)
range(5)
```

We will learn strings, lists, tuples, etc. in more detail later.

---

# Internal Working

Consider:

```python
numbers = [10, 20, 30]

for number in numbers:
    print(number)
```

Conceptually, Python does:

```text
number → 10 → execute body
number → 20 → execute body
number → 30 → execute body
no more items → loop ends
```

Unlike a basic `while` loop, we don't manually write:

```python
number += 1
```

The `for` loop automatically moves to the next item in the iterable.

---

# `for` vs `while`

### `for`

Used when we want to **iterate through items**:

```python
users = ["Amit", "Rahul", "Priya"]

for user in users:
    print(user)
```

### `while`

Used when repetition depends on a **condition**:

```python
count = 1

while count <= 3:
    print(count)
    count += 1
```

### Simple Mental Model

```text
for   → Go through these items.
while → Keep going while this condition is True.
```

---

# Variable Used in a `for` Loop

The loop variable is simply a normal variable.

```python
users = ["Amit", "Rahul"]

for user in users:
    print(user)
```

`user` is not a special Python keyword.

This is also valid:

```python
for customer in users:
    print(customer)
```

Meaningful variable names are preferred because they improve readability.

---

# `range()`

`range()` is a built-in Python function commonly used with `for` loops to generate a sequence of numbers.

Example:

```python
for number in range(5):
    print(number)
```

Output:

```text
0
1
2
3
4
```

Important:

`range(5)` does **not** include `5`.

---

# Syntax of `range()`

There are three common forms:

```python
range(stop)

range(start, stop)

range(start, stop, step)
```

---

# `range(stop)`

```python
for number in range(5):
    print(number)
```

Output:

```text
0
1
2
3
4
```

Python starts from `0` by default.

The stop value is excluded.

Therefore:

```python
range(5)
```

means:

```text
0, 1, 2, 3, 4
```

---

# `range(start, stop)`

Example:

```python
for number in range(1, 5):
    print(number)
```

Output:

```text
1
2
3
4
```

Here:

```text
start = 1
stop = 5
```

The stop value `5` is excluded.

---

# `range(start, stop, step)`

The `step` controls how much the number changes after each iteration.

Example:

```python
for number in range(1, 10, 2):
    print(number)
```

Output:

```text
1
3
5
7
9
```

Here:

```text
start = 1
stop  = 10
step  = 2
```

The sequence moves:

```text
1 → 3 → 5 → 7 → 9
```

---

# Negative Step

A negative step allows us to move backwards.

```python
for number in range(5, 0, -1):
    print(number)
```

Output:

```text
5
4
3
2
1
```

Here:

```text
start = 5
stop = 0
step = -1
```

Again, `0` is excluded.

---

# Why is the Stop Value Excluded?

This is an important Python convention.

```python
range(1, 6)
```

produces:

```text
1 2 3 4 5
```

This makes ranges easy to reason about.

For example:

```python
range(0, 10)
```

contains exactly:

```text
10 numbers
```

because:

```text
10 - 0 = 10
```

Similarly:

```python
range(5, 10)
```

contains:

```text
10 - 5 = 5 numbers
```

This design becomes especially useful when working with indexes in strings and lists.

---

# Common Examples

## Print 1–10

```python
for number in range(1, 11):
    print(number)
```

## Print even numbers

```python
for number in range(2, 11, 2):
    print(number)
```

Output:

```text
2
4
6
8
10
```

## Print odd numbers

```python
for number in range(1, 11, 2):
    print(number)
```

Output:

```text
1
3
5
7
9
```

## Countdown

```python
for number in range(10, 0, -1):
    print(number)
```

---

# `for` + `break`

`break` immediately terminates the nearest loop.

```python
for number in range(1, 6):
    if number == 3:
        break
    print(number)
```

Output:

```text
1
2
```

When `number == 3`, Python executes `break` and exits the loop.

---

# `for` + `continue`

`continue` skips the current iteration and moves to the next iteration.

```python
for number in range(1, 6):
    if number == 3:
        continue
    print(number)
```

Output:

```text
1
2
4
5
```

`3` is skipped.

---

# `for` + `range()` vs `while`

The same task can sometimes be written using either loop.

### `while`

```python
count = 1

while count <= 10:
    print(count)
    count += 1
```

### `for` + `range()`

```python
for count in range(1, 11):
    print(count)
```

When the number of iterations is clearly defined, `for` + `range()` is usually cleaner.

---

# Real World Examples

## Processing Users

```python
users = ["Amit", "Rahul", "Priya"]

for user in users:
    print(f"Processing {user}")
```

This concept can later be used for processing users retrieved from a database.

---

## Processing Orders

```python
orders = [101, 102, 103]

for order in orders:
    print(f"Processing order {order}")
```

---

## API Data

Suppose an API returns multiple records:

```python
records = ["Record 1", "Record 2", "Record 3"]

for record in records:
    print(record)
```

The same basic concept is used when processing API responses.

---

# Important Difference: `for` Does NOT Mean "Known Output"

A common misunderstanding is:

> `for` is used when we know the output and `while` when we don't.

That's not accurate.

The better distinction is:

```text
for
→ Iterating over an iterable.

while
→ Repeating while a condition remains True.
```

For example:

```python
for user in users:
```

We don't necessarily know what the users contain beforehand.

We simply want to process every user.

---

# Interview Questions

### 1. What is a `for` loop?

A `for` loop is used to iterate over an iterable one item at a time.

### 2. What is an iterable?

An iterable is an object that Python can traverse one element at a time.

### 3. Why doesn't a basic `for` loop require `count += 1`?

Because Python automatically obtains the next item from the iterable.

### 4. What is `range()`?

`range()` is a built-in function used to represent a sequence of numbers, commonly used with `for` loops.

### 5. What does `range(5)` produce?

Conceptually:

```text
0, 1, 2, 3, 4
```

The stop value is excluded.

### 6. What is the syntax of `range()`?

```python
range(start, stop, step)
```

`start` and `step` are optional.

### 7. What does `range(1, 10, 2)` produce?

```text
1, 3, 5, 7, 9
```

### 8. Can `range()` move backwards?

Yes.

```python
range(5, 0, -1)
```

produces:

```text
5, 4, 3, 2, 1
```

### 9. What happens if the iterable is empty?

The loop body doesn't execute.

```python
numbers = []

for number in numbers:
    print(number)

print("Done")
```

Output:

```text
Done
```

### 10. When would you prefer `for` over `while`?

When you want to iterate through an iterable or perform a known sequence of iterations.

---

# Summary

```text
for
→ Iterates over an iterable.

range()
→ Generates a sequence of numbers.

range(stop)
→ Starts at 0 and stops before stop.

range(start, stop)
→ Starts at start and stops before stop.

range(start, stop, step)
→ Moves by step.

Positive step
→ Moves forward.

Negative step
→ Moves backward.

break
→ Exits the nearest loop.

continue
→ Skips the current iteration.
```

Core examples:

```python
for item in items:
    print(item)
```

```python
for number in range(1, 11):
    print(number)
```

```python
for number in range(10, 0, -1):
    print(number)
```

---

# Common Mistakes

### 1. Expecting `range()` to include the stop value

Wrong assumption:

```python
range(1, 5)
```

contains:

```text
1 2 3 4 5
```

Correct:

```text
1 2 3 4
```

---

### 2. Forgetting that `range()` starts from 0

```python
range(5)
```

produces:

```text
0 1 2 3 4
```

---

### 3. Using the wrong step direction

This won't produce the expected countdown:

```python
range(5, 0, 1)
```

To move backwards, use a negative step:

```python
range(5, 0, -1)
```

---

### 4. Confusing `for` with `while`

Don't think:

```text
for = known output
while = unknown output
```

Instead:

```text
for = iterate over something
while = repeat based on a condition
```

---

# Important Points

```text
1. `for` loops iterate over iterables.

2. The loop variable receives one item at a time.

3. Python automatically moves to the next item.

4. `range()` is commonly used with `for`.

5. `range()` excludes its stop value.

6. `range(5)` → 0 to 4.

7. `range(1, 6)` → 1 to 5.

8. `range(1, 10, 2)` → 1, 3, 5, 7, 9.

9. A negative step moves backwards.

10. `break` exits the nearest loop.

11. `continue` skips the current iteration.

12. `for` is especially useful for processing collections,
    database records, API results, and repeated operations.

"""