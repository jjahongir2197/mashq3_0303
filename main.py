class Account:
    def __init__(self, owner, balance=0):
        self.owner = owner
        self.balance = balance

    def deposit(self, amount):
        self.balance += amount
        print(f"{amount} deposited")

    def withdraw(self, amount):
        if amount <= self.balance:
            self.balance -= amount
            print(f"{amount} withdrawn")
        else:
            print("Insufficient funds")

def bank_demo():
    acc = Account("Ali", 1000)
    acc.deposit(500)
    acc.withdraw(300)
    acc.withdraw(1500)

bank_demo()
