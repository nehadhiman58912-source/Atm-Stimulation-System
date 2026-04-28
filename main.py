import account

def menu():
    while True:
        print("\n1. Check Balance")
        print("2. Deposit")
        print("3. Withdraw")
        print("4. View statement")
        print("5. Exit")
        choice = int(input("Enter your choice: "))
        if choice == 1:
            account.check_balance()
        elif choice == 2:
            account.deposit()
        elif choice == 3:
            account.withdraw()
        elif choice == 4:
            account.view_transactions()
        elif choice == 5:
            print("Thank you")
            break
        else:
            print("Invalid choice!")
menu()