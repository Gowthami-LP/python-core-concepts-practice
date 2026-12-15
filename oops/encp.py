# Creating a BankAccount class
class BankAccount:

    # Initializing the account balance
    def __init__(self, balance):
        self.__balance = balance  # Storing balance as a private variable
    # Method to deposit money
    def deposit(self, amount):

        if amount > 0:
            self.__balance += amount  # Adding amount to balance
    # Method to withdraw money
    def withdraw(self, amount):

        if 0 < amount <= self.__balance:
            self.__balance -= amount  # Deducting amount from balance
        else:
            print("Invalid withdrawal")
    # Method to get the current balance
    def get_balance(self):
      return self.__balance
# Creating a bank account object
account = BankAccount(10000)
# Depositing money
account.deposit(5000)
# Withdrawing money
account.withdraw(2000)
# Printing the final balance
print(account.get_balance())