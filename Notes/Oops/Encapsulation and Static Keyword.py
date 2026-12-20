# Objects Accessing 

"""
Objects can access the attributes from outside the class by the below way and also
they can create the attributes from the outside class by the below way

"""

class Person():

    def __init__(self,name,city):
        self.name = name
        self.city = city

    def __str__(self):
        return '<{},{}>'.format(self.name,self.city)

p = Person('Shivam','Mumbai') # Object Creation
print(p)

# Below are the attritbutes of the class beign accessed by the object p.
p.name
p.city 

# Look here we have created the attribute from outside the class
p.Gender = 'male'
print(p.Gender)

# Reference Variable

"""
Here p is just a variable name which has memory address of the person.
If we only write Person() and run the code still the object will be created but the 
same will be lost in the memory as the address to that object is not stored in the 
variable.

So here p is the variable which has the memory address to the object and p is not the 
object it is reference variable to the memory address of the object Person()

"""

p = Person() 

# here both the varibale's are pointing to the same memory location.
q = p
print(id(p))
print(id(q))

# Here as both the variables are refering to the same address changes done via one 
# variable will reflect to all the objects and no new object is created using p = q

q.name = 'ankit'
print(p.name)
print(q.name)


####
#  Pass By Reference
####

"""
Basically the concept of pass by reference is that in python we can pass the object 
to the function and get the activity done through it and also return the object through 
it via return
"""

class Animal():
    def __init__(self,name,sound):
        self.name = name
        self.sound = sound

    def __str__(self):
        return '<{},{}>'.format(self.name,self.sound)


def greet(Animal):
    return (f"This is {Animal.name} and it sounds like {Animal.sound}")


""" 
So now here you can see that the object was recived and then the data in the 
variable's changed so the changes here are done in the same memory address so this 
will refelct to all the objects based on if the object is mutable then the memory will 
remains the same else the memory address will be changed.

And here as we are passing the same object reference so here the id of the object address
will be the same.
"""
def greeet(Animal):
    Animal.name = 'Dog'
    Animal.sound = 'Bhaaw'
    return Animal

a = Animal('Cat', 'Meoow')

g = greet(a)

print(g)
        
# Instance variable 

"""
 Instance Variable is a variable who's valuable depends on the objects, it is 
special variable

So here you can see that the variable s and s2 are different reference variable 
and both variable's object value returned are accoridng to there object data 
and here the self.name and other variable data is beign changed and returned are 
based on there objects value

"""


class School():

    def __init__(self,name,location,city):
        self.name = name
        self.location = location
        self.city = city

    def __str__(self):
        return(f"School Name is {self.name} and its location is {self.location} and the city is {self.city}")

s = School('Andrews','Yoga Institue', 'Mumbai')
s2 = School('Lawrence','SV Road', 'Mumbai')

print(s)
print(s2)


####
# Encapsulation
####

"""
Encapsulation is basically hiding the attributes in the code using the double underscore
__ before the variable/attributes so that no one can change the variable's data 
from outside the class but the same is still acessable or editable in using 
_classname__attributename because __attribute name is saved as __classname__attributename 
in the python's memory address

and if we really want that the other coder can use are variable then we can use the getter
and setter methods to give the value of our class to the other coder 

def get_balance(self):
    return self.__balance

def set_balance(self,new_value):
    self.__balance = new_value
"""


class Atm:

    # Constructor -> Special Function -> Super Power
    def __init__(self):
        self.__pin = ''
        self.__balance = 0
        self.__menu()

    def menu(self):
        user_input = int(input("""
            Hi how can we Help You!
            Press 1 for Balance Check.
            Press 2 for Withdrawl.
            Press 3 for Deposit.
            Press 4 for Pin Change.
            Press Anything Else for Exit()
            """))

        self.__pin = input("Enter your pin :- ")

        self.__balance = float(input("Enter you balance for security purpose: "))
        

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
        if self.__balance >= amount:
            self.__balance -= amount
            print(f"Withdrawl Sucessfull and your current balance is :- {self.balance}")
        self.menu()

    def deposit(self):
        user_pin = input("Enter Your pin:- ")
        
        if self.__pin == user_pin:
            deposit_amount = float(input("Enter you Deposit Amount:- "))
            self.__balance += deposit_amount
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
                  
obj = Atm()

####
# Collection Of Objects
####

class Person:

    def __init__(self,name,age):
        self.name = name
        self.age = age

    def __str__(self):
        return '<{},{}>'.format(self.name,self.age)
        


p1 = Person('Shivam',25)
p2 = Person('Sid',25)
p3 = Person('Arnav',25)

l = [p1,p2,p3]

# Object address will be printed here 
print(p1)
print(p2)
print(p3)

for i in l:
    print(i.name, i.age)


# Static Variable

"""
Static variable is the class variable which will be same for the object, whereas instance 
variable is different for the objects 

for eg:-  Three different variable are created with the class person here then unique id 
for all the instance variable will be same i.e (for different objects)

But if the variable is created in the class instead of inside the function or constructor
then the same will be having unique id different for all the objects 
i.e variable 1 , Variable 2, Variable 3 will behaving 1,2,3 id's it works as an primary key
basically.

For seeing counter code you can see the below code

"""


# Normal Methods / Static Methods

"""
Static methods are the methods which can be accessed without creating the object and 
static methods are of the class and can be accessed using classname.method name and
to display them you can use @staticmethod decorator from whcih you can understand that
it is a staticmethod

Whereas normal methods needs object for acessing them.
"""


class Person():

    counter = 1

    def __init__(self,name,age):
        self.name = name
        self.age = age
        Person.counter += 1

@staticmethod
def get_counter():
    return Person.counter

p1 = Person('Shivam',25)
p2 = Person('Sid',26)

print(Person.counter)
