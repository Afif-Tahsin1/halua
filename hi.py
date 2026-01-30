# Program to calculate customer due amount

bill_amount = float(input("Enter total bill amount: "))
paid_amount = float(input("Enter amount paid by customer: "))

due_amount = bill_amount - paid_amount

if due_amount > 0:
    print("Customer due amount is:", due_amount)
elif due_amount == 0:
    print("Bill is fully paid. No due amount.")
else:
    print("Extra amount paid:", abs(due_amount))
