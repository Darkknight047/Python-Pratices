num_of_expenses = int(input("Enter the number of expenses you want to Insert: "))

expenses = []
total_amount = 0

try:

    for i in range(num_of_expenses):
        name = input("Enter the name of the Expense: ")
        amount = float(input("Enter the amount of the expense: "))
        total_amount += amount

        expenses.append({
            name : amount }  ) 


except ValueError:
    print("Enter a Valid Number !")


for expense in expenses:
    for name, amount in expense.items():
        print(f"{name}: {amount}")

print(f"Your total amount is: {total_amount}")
print(expenses)


