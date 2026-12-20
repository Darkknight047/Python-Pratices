# Q1
a = [1, 2]
b = [1, 2]

print(a == b) # True
print(a is b) # False

# Q2
a = [1, 2]
b = a

print(a == b) # True
print(a is b) # True

# Q3
x = None

print(x is None) # True
print(x == None) # True

# Q4. Explain the difference between these two statements:
# a == b
# a is b
# a == b compares the whole value and a is b checks the variable is refernce to the smae object or not

# Q5 What does the id() function represent?
# Id function returns unique identity of an object during its lifetime.

# Q6 Is this code reliable across all Python implementations?
a = 1000
b = 1000
print(a is b)
# No because it will check variables referencing however it will return true for this
# case as the int object are immutable but for mutable objects this ill not work

# Q7 Coding Question
# Write a program that creates one list, assigns it to another variable, modifies the second variable using
# .append(), and prints:

# Both lists
a = [1,2]
b = a
b.append(3)
print(a)
print(b)
print(a == b) # True
print(a is b) # True
# Then explain the output.
print(a)
print(b)
print(a == b) # false because whole list has been appended into list b [[1, 2]]
print(a is b) # False because lists are mutable

# Q 8 Conceptual Question
# Why does Python provide both == and is instead of just one comparison operator?
# both are useful in there own way i think and explain me this please

