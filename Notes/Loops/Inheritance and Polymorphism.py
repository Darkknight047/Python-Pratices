"""
Class Relationships:
1) Aggregation
2) Inheritance

<----Aggregation---->

Aggregation is basically the relationship between the two classes logically but not 
technically.

For eg:-  Class Customer has address object and Class Address has its key attributes 
like city,phone_number,pin_code etc.

another example includes like Class School has other objects like Standards, Divisions,
Students, Teachers etc.

So Aggreation is like relationship between the Classes but technically the Classes does
not owns or control the other classes ok.

Aggregation Example Below.

"""

class Customer:

    def __init__(self,name,gender,age,address): # Here address is an Object
        self.name = name
        self.gender = gender
        self.age = age
        self.address = address

    def print_address(self):
        print(self.address.city,self.address.pin,self.address.state)


class Address:

    def __init__(self,city,pin,state):
        self.city = city
        self.pin = pin
        self.state = state

add = Address("Mumbai",400055,"Maharashtra")

cust1= Customer("Shivam","Male",25,add)

cust1.print_address()


"""
<----Inheritance---->

Inheritance is basically Child Class can access parent's class all the things constructor,
attributes method and etc but the same should not be private.

Please also note that if the Child class has Constructor then the Parent class contructor 
could not be accessed but there is also another way to access that using SUPER.

So What Gets Inhertited ?
Constructor
Non Private Variables
Non Private Methods

Inheritance Code Example
""" 

class User():

    def __init__(self,Name,password):
        self.name = Name
        self.password = password


class student(User):

    def get_details(self):
        print(self.name,self.password)


# user1 = User("Shivam","Xyz123")

student1 = student("Shivam","Xyz123")

print(student1.name)
print(student1.password)
data = student1.get_details()