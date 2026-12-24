# Type	Syntax	Meaning
# Public	name	Accessible normally
# Protected	_name	Intended for internal/subclass use
# Private	__name	Name-mangled by Python

class BankAccount:

    def __init__(self, balance):
        self.__balance = balance

    def deposit(self, amount):
        self.__balance += amount

    def get_balance(self):
        return self.__balance

account = BankAccount(1000)

account.deposit(500)

print(account.get_balance())

