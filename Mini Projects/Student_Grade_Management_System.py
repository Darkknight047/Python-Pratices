"""🎓 Business Rules

If marks are:

Marks	Grade
90–100	A
75–89	B
60–74	C
35–59	D
0–34	Fail

⭐ Additional Requirement

After printing the grade:

If the student scored 90 or above, also print:

Excellent Performance!

If the student failed:

Needs Improvement.
"""



try:
    name = input("Please enter your name: ")
    marks = int(input("Please Enter Your Marks: "))
    if not name:
        print("Please Enter the Name: ")
    elif marks < 0 or marks >100:
        print("Please enter a value between 0 and 100")

    else:
        print(f'Name: {name}')
        if marks >= 90:
            print("Grade: A")
            print("Excellent Performance!")
        elif marks>=75:
            print("Grade: B")
        elif marks >=60 :
            print("Grade: C")
        elif marks >= 35 :
            print("Grade: D")
        else:
            print("Grade: Fail")
            print("Needs Improvement!")

except ValueError as e:
    print("error:",str(e))