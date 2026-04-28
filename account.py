import data

def check_balance():
    print("Your current balance is: ",data.bal)

def deposit():
    amnt=int(input("Enter the amount to deposit: "))
    if amnt > 0:
        data.bal += amnt
        data.transactions.append(f"Deposited: {amnt}")
        print("Deposited successfully.")
    else:
        print("Invalid amount!")

def withdraw():
    amnt=int(input("Enter the amount to withdraw: "))
    if amnt <= data.bal:
        data.bal -= amnt
        data.transactions.append(f"Withdrew: {amnt}")
        print("Withdrawn successfully.")
    else:
        print("Insufficient balance!")

def view_transactions():
    if not data.transactions:
        print("No transactions yet.")
    else:
        print("\nTransaction History:")
        for t in data.transactions:
            print(t)