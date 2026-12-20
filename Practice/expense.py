e1 = {"name":"Apple","amount":50}
e2 = {"name":"mobile","amount":5000}
e3 = {"name":"Laptop","amount":100000}

expenses = [e1,e2,e3]
total =  0

for expense in expenses:
    total += expense['amount']
    print (f"{expense['name']}: {expense['amount']}")

print(f"Total Amount is {total}")






