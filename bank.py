accounts = {}

# Create Account
def create_account():
    acc_no = input("Enter Account Number: ")
    name = input("Enter Name: ")
    balance = float(input("Enter Initial Amount: "))

    accounts[acc_no] = {
        "name": name,
        "balance": balance
    }

    print("Account Created Successfully")


# Deposit Money
def deposit():
    acc_no = input("Enter Account Number: ")

    if acc_no in accounts:
        amount = float(input("Enter Deposit Amount: "))
        accounts[acc_no]["balance"] += amount
        print("Money Deposited Successfully")
    else:
        print("Account Not Found")


# Withdraw Money
def withdraw():
    acc_no = input("Enter Account Number: ")

    if acc_no in accounts:
        amount = float(input("Enter Withdraw Amount: "))

        if amount <= accounts[acc_no]["balance"]:
            accounts[acc_no]["balance"] -= amount
            print("Withdrawal Successful")
        else:
            print("Insufficient Balance")
    else:
        print("Account Not Found")


# Check Balance
def check_balance():
    acc_no = input("Enter Account Number: ")

    if acc_no in accounts:
        print("Current Balance:", accounts[acc_no]["balance"])
    else:
        print("Account Not Found")


# Display Account Details
def display_details():
    acc_no = input("Enter Account Number: ")

    if acc_no in accounts:
        print("\n----- Account Details -----")
        print("Account Number :", acc_no)
        print("Customer Name :", accounts[acc_no]["name"])
        print("Balance :", accounts[acc_no]["balance"])
    else:
        print("Account Not Found")


while True:
    print("\n===== BANK MANAGEMENT SYSTEM =====")
    print("1. Create Account")
    print("2. Deposit Money")
    print("3. Withdraw Money")
    print("4. Check Balance")
    print("5. Display Details")
    print("6. Exit")

    choice = input("Enter Your Choice: ")

    if choice == "1":
        create_account()

    elif choice == "2":
        deposit()

    elif choice == "3":
        withdraw()

    elif choice == "4":
        check_balance()

    elif choice == "5":
        display_details()

    elif choice == "6":
        print("Thank You!")
        break

    else:
        print("Invalid Choice!")