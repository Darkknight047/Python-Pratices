# Class is a blueprint for an object that how the object will behave.

# Here below you can see what is object and what is class and instance

l = list()  
"""
Here above l is the object and list() is the class.

Here l is referig to the list class and what do we mean by list class is that 
list is a built-in class in python created by someone and now we can use it.

Here we create the list using the below syntax usually and the above one method 
can also be used to create the object/instance and the below used method is called object literal 
so that we do not require to longway of creating the list or other classes in the python 
for eg :- list(), str()

"""

l = [1,2,3]


"""
and regarding the instance l is also called as instance of class list() because it has 
relationship with the class list()

So basically we can say that object is refernce to its memory location and 
instance is the relationship between the class and the instance/object
"""

# Creating ATM Class for Practice and make sure that the class name is created using 
# pascal case for eg:-  HelloWorld


""" Rules

1)  If you want to create a variable inside the class then you need to create it
inside the constructor.

2) when we create a variable we need to put self.variable basically self. before
variable name.
"""

""" Constructor 

Constructor is a function inside the class but it is a special funciton which has a
super power where code inside the constructor get called automatically when we create 
an object of that class, whereas to execute the codes inside the normal function we 
need to call the specific function.

"""


class Atm:

    # Constructor -> Special Function -> Super Power
    def __init__(self):
        self.pin = ''
        self.balance = 0
        self.menu()

    def menu(self):
        user_input = int(input("""
            Hi how can we Help You!
            Press 1 for Balance Check.
            Press 2 for Withdrawl.
            Press 3 for Deposit.
            Press 4 for Pin Change.
            Press Anything Else for Exit()
            """))

        self.pin = input("Enter your pin :- ")

        self.balance = float(input("Enter you balance for security purpose: "))
        

        if user_input == 1:
            self.balance_check()
        elif user_input ==2:
            self.withdrawl()
        elif user_input == 3:
            self.deposit()
        elif user_input == 4:
            self.pin_change()
        else:
            exit()

    def balance_check(self):
        print("Your Balance is: ",self.balance)
        self.menu() 

    def withdrawl(self):
        amount = float(input("Enter the Amount: "))
        if self.balance >= amount:
            self.balance -= amount
            print(f"Withdrawl Sucessfull and your current balance is :- {self.balance}")
        self.menu()

    def deposit(self):
        user_pin = input("Enter Your pin:- ")
        
        if self.pin == user_pin:
            deposit_amount = float(input("Enter you Deposit Amount:- "))
            self.balance += deposit_amount
            print("Your amount Deposited Sucessfully")
            print(f"Your current balance is :- {self.balance}")
       
        else:
            print("Enter Correct Pin")

        self.menu()

    def pin_change(self):
        old_pin = input("Enter You Old Pin :- ")
        new_pin = input("Enter You Old Pin :- ")

        if old_pin == self.pin:
            self.pin == new_pin
            print("Your pin has been changed Successfully !")
        else:
            print("Enter Correct old pin !")

        self.menu()
                  
atm = Atm()


# Method Vs Function

"""
Functions inside the class are called as method and the functions outside the class 
and work independently are called function
"""

l = [1,2,3]
len(l)  # here len is a function 
l.append(5) # here append is a method


#  Magic Methods -> Dunder Method

"""
Magic Methods are the methods/function which has super power of getting called once 
the object has been created for that class.

It is created using the below syntax.

__methodName__

Code inside the constructor is used for automatically getting call the things,
so that those acitivity's does not depend on any specific task by the user or 
rely on users activity like code of connecting to the database, internet, etc....

"""

#  Golden rule of OOPS 

"""
Methods of the class itself cannot talk/call the other methods of the class and to 
solve this problem self is beign used
"""

# Self 

"""
Self is nothing but the object itself and you can compare the same using the id() and
self is just a naming convention you can use anything inplace of that like salman khan 
will also work.

So whenever we need to talk/call inside the class then we need to use self.
"""

# Below are the some Magic Methods 

"""
__str__ 

It is used to diplay the output once the print() is used on object then the output 
returned is displayed by this Magic method only.

Same for other activities like add, sub, div and multiplication between the 2 
objects below Magic methods are used and most importantly that if we do below activity 
of adding / sub / div etc...

obj1 = [1,2,3]
obj2 = [1,2,3,4]

print(obj1 + obj2)

So here obj1 will be self and obj2 will be other and the below method will be created 
like this.

def __add__(self,other):

Similarly for all the other Magic methods and once the +,-,* signs are used its 
corresponding magic method will be triggered automatically.
"""
