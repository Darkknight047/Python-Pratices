# Q1 — Predict the output
for i in range(2):

    for j in range(3):
        print(i, j)
"""
Output
0 0
0 1 
1 0
1 1
2 0
2 1    
"""

# Q2 How many times will this execute?
for i in range(5):

    for j in range(4):
        print("Hello")

# 5 X 4 = 20

# Q 3
for i in range(3):

    for j in range(3):

        if j == 1:
            break

        print(i, j)

""" 
Output
0 0
1 0
2 0
"""

# Q 4 What Happens here
for i in range(3):

    for j in range(3):

        if j == 1:
            continue

        print(i, j)

"""
Output
0 0
0 2
1 0
1 2
2 0
2 2
Continue will skips the rest of the code and continue to execute next cycle of loop
"""

"""Q5 — Reasoning

Why does the inner loop restart from the beginning for every new iteration of the outer loop?

Explain it in your own words.

Inner loop works like an child loop where it goes through each iteration for the single iteration of a 
parent loop
"""

"""
Q6 — Coding
Write nested loops that produce:

1 1
1 2
1 3
2 1
2 2
2 3
3 1
3 2
3 3
"""

for i in range(1,4):

    for j in range(1,4):
        print(i,j)

"""
Q7 — Backend Thinking
Imagine an API returns:
3 customers
and each customer has:
5 orders
If you need to process every order of every customer, would nested loops make sense?
Explain why.

Yes because we need to go through the each orders of a single customer eg:- 
Customer 1 has orders of 
cake, samosas, vada pav, Coke,Medu vada 
and so on for other orders too 
"""

"""
Q8 — Interview

What is the major disadvantage of excessive nested loops?
Think about:
readability
performance
complexity

Readability: Too many nested levels make code difficult to understand.

Performance: If loops are nested, the number of operations can grow rapidly.
For example:

for i in range(n):
    for j in range(n):
        ...

roughly performs:

n × n = n²

operations → O(n²).

Complexity: As nesting increases, reasoning about the program becomes harder.
"""
