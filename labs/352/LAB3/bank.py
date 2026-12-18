# Class
class BankAccount:
    def __init__(self, account_number, owner, balance=0):
        self.account_number = account_number
        self.owner = owner
        self.balance = balance

    #methods
    def deposit(self, amount):
            amount = float(amount)
            if amount > 0:
                self.balance += amount
                print(f"Deposited ${amount}. New balance: ${self.balance}.")
            else:
                raise ValueError("Deposit amount must be positive.")
    #withdrawl method
    def withdraw(self, amount):
            amount = float(amount)
            if amount > 0:
                if amount <= self.balance:
                    self.balance -= amount
                    print(f"Withdrew ${amount}. New balance: ${self.balance}.")
                else:
                    raise ValueError("Insufficient funds for withdrawal.")
            else:
                raise ValueError("Withdrawal amount must be positive.")
    def __str__(self):
        return f"Account Number: {self.account_number}, Owner: {self.owner}, Balance: ${self.balance}"