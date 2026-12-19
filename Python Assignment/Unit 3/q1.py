

# Unit 3 - Q3.1
# Multi-Account Banking Application

class BankAccount:

    total_accounts = 0
    interest_rate = 5

    def __init__(self, acc_no, name, balance):
        self._acc_no = acc_no
        self.name = name
        self.__balance = balance

        self.history = []

        BankAccount.total_accounts += 1

    def deposit(self, amount):
        if amount > 0:
            self.__balance += amount
            self.history.append("Deposited: " + str(amount))
            print("Amount deposited successfully")
        else:
            print("Invalid amount")

    def withdraw(self, amount):
        if amount <= self.__balance and amount > 0:
            self.__balance -= amount
            self.history.append("Withdrawn: " + str(amount))
            print("Amount withdrawn successfully")
        else:
            print("Insufficient balance")

    def transfer(self, other, amount):
        if amount > 0 and amount <= self.__balance:
            self.__balance -= amount
            other.__balance += amount

            self.history.append("Transferred: " + str(amount))
            other.history.append("Received: " + str(amount))

            print("Transfer successful")
        else:
            print("Transfer failed")

    def display(self):
        print("\nAccount Number:", self._acc_no)
        print("Name:", self.name)
        print("Balance:", self.__balance)
        print("History:", self.history)

    @classmethod
    def update_interest(cls, rate):
        cls.interest_rate = rate

    @staticmethod
    def validate_account(acc_no):
        return acc_no.isdigit() and len(acc_no) == 6


accounts = {}

while True:

    print("\n1. Create Account")
    print("2. Deposit")
    print("3. Withdraw")
    print("4. Transfer")
    print("5. Display Account")
    print("6. Update Interest Rate")
    print("0. Exit")

    choice = int(input("Enter choice: "))

    if choice == 1:
        acc = input("Enter 6 digit account number: ")

        if BankAccount.validate_account(acc):
            name = input("Enter name: ")
            balance = float(input("Enter initial balance: "))

            accounts[acc] = BankAccount(acc, name, balance)
            print("Account created successfully")
        else:
            print("Invalid account number")

    elif choice == 2:
        acc = input("Enter account number: ")

        if acc in accounts:
            amount = float(input("Enter amount: "))
            accounts[acc].deposit(amount)
        else:
            print("Account not found")

    elif choice == 3:
        acc = input("Enter account number: ")

        if acc in accounts:
            amount = float(input("Enter amount: "))
            accounts[acc].withdraw(amount)
        else:
            print("Account not found")

    elif choice == 4:
        a = input("Sender account: ")
        b = input("Receiver account: ")

        if a in accounts and b in accounts:
            amount = float(input("Enter amount: "))
            accounts[a].transfer(accounts[b], amount)
        else:
            print("Account not found")

    elif choice == 5:
        acc = input("Enter account number: ")

        if acc in accounts:
            accounts[acc].display()
        else:
            print("Account not found")

    elif choice == 6:
        rate = float(input("Enter new interest rate: "))
        BankAccount.update_interest(rate)
        print("New Interest Rate:", BankAccount.interest_rate)

    elif choice == 0:
        print("Total Accounts:", BankAccount.total_accounts)
        break

    else:
        print("Invalid choice")

