from abc import ABC, abstractmethod


# Abstract Class
class BankAccount(ABC):

    def __init__(self, name, balance):
        self.name = name
        self.__balance = balance     # Private variable (Encapsulation)

    # Deposit Method
    def deposit(self, amount):
        self.__balance += amount
        print(f"₹{amount} Successfully Deposited.")

    # Withdraw Method
    def withdraw(self, amount):
        if amount <= self.__balance:
            self.__balance -= amount
            print(f"₹{amount} Successfully Withdrawn.")
        else:
            print("Insufficient Balance!")

    # Check Balance
    def check_balance(self):
        print(f"Current Balance = ₹{self.__balance}")

    # Getter Method
    def get_balance(self):
        return self.__balance

    # Setter Method
    def set_balance(self, balance):
        self.__balance = balance

    # Abstract Method
    @abstractmethod
    def account_type(self):
        pass


# Child Class
class SavingAccount(BankAccount):

    def account_type(self):
        print("Account Type : Saving Account")


# Child Class
class CurrentAccount(BankAccount):

    def account_type(self):
        print("Account Type : Current Account")


# ---------------------- MAIN PROGRAM ----------------------

print("=" * 70)
print("                 BANK MANAGEMENT SYSTEM")
print("=" * 70)

name = input("Enter Customer Name : ")
balance = float(input("Enter Initial Balance : ₹"))

print("\nSelect Account Type")
print("1. Saving Account")
print("2. Current Account")

choice = int(input("Enter Choice : "))

if choice == 1:
    account = SavingAccount(name, balance)

elif choice == 2:
    account = CurrentAccount(name, balance)

else:
    print("Invalid Choice")
    exit()

while True:

    print("\n" + "=" * 50)
    print("               MENU")
    print("=" * 50)
    print("1. Deposit")
    print("2. Withdraw")
    print("3. Check Balance")
    print("4. Account Type")
    print("5. Exit")

    option = int(input("Enter Your Choice : "))

    if option == 1:
        amount = float(input("Enter Deposit Amount : ₹"))
        account.deposit(amount)

    elif option == 2:
        amount = float(input("Enter Withdraw Amount : ₹"))
        account.withdraw(amount)

    elif option == 3:
        account.check_balance()

    elif option == 4:
        account.account_type()

    elif option == 5:
        print("\nThank You For Visiting Our Bank.")
        break

    else:
        print("Invalid Choice! Please Try Again.")