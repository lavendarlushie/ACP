total_bill = float(input("Enter total bill amount: "))
amount_paid = float(input("Enter amount paid: "))

due_amount = total_bill - amount_paid

if due_amount > 0:
    print("Customer still has to pay:", due_amount)
elif due_amount == 0:
    print("Bill is fully paid. No due amount.")
else:
    print("Extra paid! Return balance:", - due_amount)
