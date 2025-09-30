def withdraw(balance, amount):
    if amount <= balance:
        return balance - amount
    else:
        print("Insufficient balance!")
        return balance

def deposit(balance, amount):
    return balance + amount

balance = 1000 
print("Welcome to ATM")
print("1. Check Balance\n2. Deposit\n3. Withdraw")

choice = int(input("Enter your choice: "))

if choice == 1:
    print("Your Balance:", balance)
elif choice == 2:
    amount = float(input("Enter deposit amount: "))
    balance = deposit(balance, amount)
    print("Updated Balance:", balance)
elif choice == 3:
    amount = float(input("Enter withdrawal amount: "))
    balance = withdraw(balance, amount)
    print("Updated Balance:", balance)
else:
    print("Invalid choice")
