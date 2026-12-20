num_of_expenses = int(input("Enter the Number of Expenses You want to Enter: "))

expenses = {}
total_amount = 0


for i in range(num_of_expenses):
    name = input("Enter the Name: ") 
    amount = int(input("Enter the amount: "))
    expenses[name] = amount
    total_amount += amount


print("---- Printing your Expense List ----")

for name, amount in expenses.items():
    print(f"{name}: {amount}")

print(f"Your total amount is : {total_amount}")
