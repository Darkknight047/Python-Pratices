num_of_expenses = int(input("Enter the Number of Expenses You want to Enter: "))

expenses = {}
total_amount = 0


for i in range(num_of_expenses):
    name = input("Enter the Name: ") 
    amount = float(input("Enter the amount: "))
    expenses[name] = amount
    total_amount += amount


print("---- Printing your Expense List ----")

for name, amount in expenses.items():
    print(f"{name}: {round(amount,2)}")

print(f"Your total amount is : {round(total_amount,2)}")
