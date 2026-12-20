"""Interview Questions
What is the purpose of match-case?
Match-Case is used for easy code readability purpose

Why was match-case introduced in Python?
It was introduced so that the coding becomes less and easily for understandable.

What is the difference between match-case and if...elif...else?
There is no such difference in both of them as per the working.

What does case _ mean?
Case_ is like else statement for unknown values

Can match-case replace every if...elif...else?
No because match case cannot be used for conditional operations using arthimetic.

When should you use match-case?
when we want to provide the output for the know fixed values

Can multiple values be matched in one case?
Yes using | which is basicaly or

Which Python version introduced match-case?
Dont know

"""

# Q1
# Predict the output.
day = 2

match day :
    case 1 :
        print("Monday")
    case 2 :
        print("Tuesday") # Tuesday
    case _:
        print("Invalid")

# Q2
# Predict the output.
status = 500

match status:
    case 200:
        print("Ok")
    case 404:
        print("Not found")
    case _:
        print("Error")  # Error

"""
Q3
What does case _ do?
Explain in your own words.
It is like else which is used for handling unknow values

Q4
Why is match-case cleaner than writing 20 elif statements?
Because it is cleaner and easier to understand.

Q5
Should you use match-case here?
if marks >= 90:

Ans No because match case does not support conditional calculations like if else
"""
"""
Q6
# Rewrite this using match-case.

if role == "admin":
    print("Admin")

elif role == "user":
    print("User")

else:
    print("Guest")
    """

role = "admin"

match role:

    case "admin":
        print("Admin") # Admin
    case "user":
        print("User")
    case _:
        print("Guest")

"""
Q7 (Coding)
Ask the user to enter:
1
2
3
4

display 
1 → Add
2 → Edit
3 → Delete
4 → Exit
Anything else → Invalid Option
"""

a = int(input("Enter the Number"))

match a :
    case 1 :
        print("Add")
    case 2:
        print("Edit")
    case 3:
        print("Delete")
    case 4:
        print("Exit")
    case _:
        print("Invalid")

"""
Q8 (Reasoning)
Suppose you're building a REST API.
The action received from the frontend can be:

create
update
delete
read

Would you prefer:
match-case
or
if...elif...else

Explain your reasoning.

Ans :- In this case as the values are fixed i would like to use the match case because it will be easier 
to right and understandable
"""