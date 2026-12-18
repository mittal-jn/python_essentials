from bank import BankAccount


class SavingsAccount(BankAccount):
    def __init__(self, account_number, owner, balance=0, interest_rate=0.05):
        super().__init__(account_number, owner, balance)
        self.interest_rate = interest_rate

    def apply_interest(self):
        interest = self.balance * self.interest_rate
        self.balance += interest
        print(f"Interest added: ${interest:.2f}. New balance: ${self.balance:.2f}.")

    def __str__(self):
        return (
            f"Savings Account Number: {self.account_number}, Owner: {self.owner}, "
            f"Balance: ${self.balance:.2f}, Interest Rate: {self.interest_rate * 100:.2f}%"
        )


def main():
    savings_account = SavingsAccount("67890", "Bob", 2000, 0.03)
    print(savings_account)
    savings_account.apply_interest()
    savings_account.deposit(300)
    savings_account.withdraw(100)
    print(savings_account)


if __name__ == "__main__":
    main()