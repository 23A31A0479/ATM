balance = 1000
while True:
    print("\n1. Check Balance")
    print("2. Desposit")
    print("3. Withdraw")
    print("4. Exit")
    choice = int(input("Enter your choice:"))
    if choice == 1:
        print("Balance:",balance)
    elif choice == 2:
        amount = int(input("Enter desposit amount"))
        balance += amount
        print("Amount Desposited Successfully!")
    elif choice == 3:
        amount = int(input("Enter withdraw amount:"))
        if amount <= balance:
            balance -= amount
            print("Amount withdrawn Successfully!")
        else:
            print("Insufficient Balance!")
    elif choice == 4:
        print("Thank You!")
        break
    else:
        print("Invalid Choice!")