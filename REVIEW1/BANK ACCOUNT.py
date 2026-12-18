class InsufficientFundsError(Exception):
    pass

class BankAccount:
    def __init__(self, owner, balance):
        self.owner = owner
        self.balance = balance

    def deposit(self, amount):
        self.balance += amount
        print("Deposited:", amount)

    def withdraw(self, amount):
        if amount > self.balance:
            raise InsufficientFundsError("Not enough balance")
        self.balance -= amount
        print("Withdrawn:", amount)

    def show_balance(self):
        print("Current Balance:", self.balance)

name = input("Enter owner name: ")
balance = float(input("Enter starting balance: "))

acc = BankAccount(name, balance)

deposit = float(input("Enter deposit amount: "))
acc.deposit(deposit)

try:
    withdraw = float(input("Enter withdrawal amount: "))
    acc.withdraw(withdraw)

except InsufficientFundsError as e:
    print("Error:", e)

acc.show_balance()