class InsufficientFundsError(Exception):
    """Raised when a withdrawal exceeds the available balance."""


class BankAccount:
    def __init__(self, account_number, owner, balance=0):
        self.account_number = account_number
        self.owner = owner
        self.balance = balance

    def deposit(self, amount):
        amount = float(amount)
        if amount > 0:
            self.balance += amount
            print(f"Deposited ${amount}. New balance: ${self.balance}.")
        else:
            raise ValueError("Deposit amount must be positive.")

    def withdraw(self, amount):
        amount = float(amount)
        if amount > 0:
            if amount <= self.balance:
                self.balance -= amount
                print(f"Withdrew ${amount}. New balance: ${self.balance}.")
            else:
                raise InsufficientFundsError(f"Insufficient funds: Cannot withdraw ${amount} from account {self.account_number}.")
        else:
            raise ValueError("Withdrawal amount must be positive.")

    def __str__(self):
        return f"Account Number: {self.account_number}, Owner: {self.owner}, Balance: ${self.balance}"


def main():
    account = BankAccount("12345", "Alice", 1000)
    print(account)
    account.deposit(500)
    account.withdraw(2000)
    print(account)


if __name__ == "__main__":
    main()