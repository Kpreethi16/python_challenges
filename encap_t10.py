class BanckAccount():
    def __init__ (self,balance=0):
        self.__balance = balance #private attribute

    def deposite(self,amount):
        if amount > 0:
            self.__balance += amount
            print(f"Deposited: {amount}.")
        else:
            print("Deposit amount must be positive.")

    def withdraw(self,amount):
        if 0 < amount <= 0:
            print("Withdrawal amount must be positive.")
        elif amount > self.__balance:
            print("Insufficient funds or invalid withdrawal amount.")
        else:
            self.__balance -= amount
            print(f"Withdrew: {amount}.")
    def get_balance(self): 
        return self.__balance       



account = BanckAccount(1000)
account.deposite(500)
account.withdraw(200)
account.withdraw(2000)
print(f"Current Balance: {account.get_balance()}")
