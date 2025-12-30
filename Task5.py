class BankAccount:
    def __init__(self, owner, balance):
        self.owner = owner
        self.balance = balance
    def deposit(self, amount):
        self.balance += amount
    def withdraw(self, amount):
        if self.balance - amount < 0:
            return print("Not enough funds")
        else:
            self.balance -= amount
    def __str__(self):
        return f"Balance: {self.balance}"

MySelf = BankAccount("John", 10000)
MySelf.deposit(100)
MySelf.withdraw(1000)
print(MySelf)
MySelf.withdraw(1000000)

