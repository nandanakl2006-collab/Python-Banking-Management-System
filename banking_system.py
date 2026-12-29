from decimal import Decimal, InvalidOperation


class BankAccount:
    def __init__(self, name, account_number):
        self.name = name
        self.account_number = account_number
        self.__balance = Decimal("0.00")
        self.__transactions = []

    def deposit(self, amount):
        if amount <= 0 or not amount.is_finite():
            print("Invalid deposit amount!")
            return

        self.__balance += amount
        self.__transactions.append(f"Deposited: Rs.{amount:.2f}")
        print("Deposit successful!")

    def withdraw(self, amount):
        if amount <= 0 or not amount.is_finite():
            print("Invalid withdrawal amount!")
        elif amount > self.__balance:
            print("Insufficient balance!")
        else:
            self.__balance -= amount
            self.__transactions.append(f"Withdrawn: Rs.{amount:.2f}")
            print("Withdrawal successful!")

    def check_balance(self):
        print(f"Current Balance: Rs.{self.__balance:.2f}")

    def transaction_history(self):
        print("\nTransaction History:")
        if not self.__transactions:
            print("No transactions yet.")
        for transaction in self.__transactions:
            print(transaction)


class SavingsAccount(BankAccount):
    def account_type(self):
        return "Savings Account"


def read_amount():
    try:
        amount = Decimal(input("Enter amount: "))
        if not amount.is_finite():
            raise ValueError
        return amount
    except (InvalidOperation, ValueError):
        print("Please enter a valid amount.")
        return Decimal("-1")


accounts = {}

while True:
    print("\n===== BANKING MANAGEMENT SYSTEM =====")
    print("1. Create Account")
    print("2. Deposit")
    print("3. Withdraw")
    print("4. Check Balance")
    print("5. Transaction History")
    print("6. Exit")

    choice = input("Enter your choice: ")

    if choice == "1":
        name = input("Enter your name: ").strip()
        acc_no = input("Enter account number: ").strip()

        if not name or not acc_no:
            print("Name and account number are required!")
        elif acc_no in accounts:
            print("Account already exists!")
        else:
            accounts[acc_no] = SavingsAccount(name, acc_no)
            print("Account created successfully!")

    elif choice in ["2", "3", "4", "5"]:
        acc_no = input("Enter account number: ").strip()

        if acc_no not in accounts:
            print("Account not found!")
            continue

        account = accounts[acc_no]

        if choice == "2":
            account.deposit(read_amount())

        elif choice == "3":
            account.withdraw(read_amount())

        elif choice == "4":
            account.check_balance()

        elif choice == "5":
            account.transaction_history()

    elif choice == "6":
        print("Thank you for using our Banking System!")
        break

    else:
        print("Invalid choice!")