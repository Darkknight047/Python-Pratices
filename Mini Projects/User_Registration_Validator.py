

try:
    username = input("Enter your Name: ")
    age = int(input("Enter Your Age: "))
    membership = input("Premium Membership (yes or no):").lower()

    if not username:
        print(f'Please Enter UserName')
    elif age <=0 or age > 125:
        print(f'Please Enter a valid Age')
    elif membership not in ("yes", "no"):
        print(f"Membership value must be in Yes or No")
    elif username:
        if age:
            if age < 18:
                print(f'Registration Failed\n User must be above 18 years old')
            elif age >= 18 and membership == "yes".lower():
                print("Premium Account created")
            elif age >=18 and membership == "no".lower():
                print("Standard Account created")


except ValueError as e:
    print('error:', str(e))




