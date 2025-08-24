class BankAccount:
    def __init__(self, account_number, balance=0.0):
        self.__account_number = account_number
        self.__balance = balance
    def deposit(self, amount):
        if amount > 0:
            self.__balance += amount
            print(f"Deposited: {amount}")
        else:
            print("Deposit amount must be positive.")
    def withdraw(self, amount):
        if amount > self.__balance:
            print("Insufficient balance! Withdrawal denied.")
        elif amount <= 0:
            print("Withdrawal amount must be positive.")
        else:
            self.__balance -= amount
            print(f"Withdrew: {amount}")
    def get_account_details(self):
        print(f"Account Number: {self.__account_number}")
        print(f"Current Balance: {self.__balance}")
account1 = BankAccount("ACC12345", 1000.0)
account1.get_account_details()
account1.deposit(500)
account1.withdraw(200)
account1.withdraw(2000)
account1.get_account_details()
