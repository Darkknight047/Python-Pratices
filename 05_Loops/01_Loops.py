"""
Interview Questions

What is a while loop?
A while loop repeatedly executes a block of code as long as its condition evaluates to True.
The loop stops when the condition becomes False.

Why do we use loops?
We use loops for repeptietive task so that the coding could be easy.

What are the three parts of a while loop?
Initialization => count = 1
Condition.  => while count > 5
variable increment /decrement  => count = count + 1

What causes an infinite loop?
If an variable is not updated in the end then it causes Infinnite loop

What happens if the condition is False initially?
The loop will not even start

What is the difference between a loop and a conditional statement?
| if                    | while                       |
| --------------------- | --------------------------- |
| Checks condition once | Checks condition repeatedly |
| Executes at most once | Executes multiple times     |


When would you choose a while loop over a for loop? (We'll answer this fully after learning for.)
Baiscally While loop is used when we dont know the output and for loop is used when we  know the output
"""

# Practice Questions
# What are the three essential parts of a while loop?
# Condition,output, Variable increment/decrement

# Q2
# Predict the output:

count = 1

while count <=3:
    print(count)
    count += 1 # 1,2,3

# Q3
# Predict the Output
count = 5

while count < 5:
    print("Hello") # Loops Never Starts and additionally no variable evaluation is written

# Q4
# Why does the following program never stop?
count = 1

while count <5:
    print(count)
# Because The Variable count always references 1 and the same is not updated.

# Q5
# Predict the Output.
count = 3

while count > 0:
    print(count)
    count -=1 # 3,2,1

# Q6
# What is an infinite loop, and how can it happen?
# Infinite loop is caused when the variable remains the same and the condition is neve met.

# Q7
# What's wrong with this code?
number = 1

while number <= 10:
    print(number)
    number -= 1
# Code is not wrong but he value supplied is wrong.

"""
Q8 (Reasoning)
Suppose you're building a login system that gives users 3 password attempts.
Would you use:

if
while

Explain why.

I will use While loop and in that we can use If but for repetition of code using of 
while loop would be good.
"""