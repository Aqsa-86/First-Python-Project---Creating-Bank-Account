import datetime  # import the date and time so that you can get current date and time


class Account():  # Created a class with an instance Called Account

    @staticmethod  #
    def current_time():
        time = datetime.datetime.now()  # and stores the current date and time
        return time  # Returns the datetime object.

    def __init__(self, name, balance):  # constructor

        self._name = name  # Stores the account holder’s name in the instance attribute (_name) understore means the internal/ protected
        self._balance = balance  # Stores the starting balance in balance
        print(f'Account created for {name}')  # Prints a creation message

        self.trans_list = [(Account.current_time(), balance)]  # transaction list tb create ho jab Account create ho
        self.show_trans()  # Calls the instance method show_trans() to print the transaction history right after account creation.

    def deposit(self, amount):  # Defines deposit method which accepts amount to add to the balance

        if amount > 0:  # if amount is greater than 0
            self._balance += amount  # then Adds the deposit amount to the balance
            self.show()  # now show the current balance
            self.trans_list.append((Account.current_time(), amount))

    def withdraw(self, amount):  # define withdraw methods to  remove the money
        if amount > 0 and self._balance >= amount:  # if amount is greater than 0 and balance is greater than or euqal to amount then
            self._balance -= amount  # Subtracts the withdraw amount from the balance.
            self.show()
            self.trans_list.append((Account.current_time(), -amount))  # append: Adds a new item to the end of the list.

        else:
            print(
                f'Sorry Brother/Sister you dont have enough money {self._name}')  # Prints an error message when funds are insufficient

    def show(self):
        print(f'{self._name} Balance is {self._balance}')  # Prints the account holder’s name and current balance.

    def show_trans(self):  # prints the transaction history.

        for date, amount in self.trans_list:
            if amount > 0:  # If amount is positive...
                trans_type = 'Deposit'  # label it as Deposit.
            else:
                trans_type = 'Withdraw'  # label it Withdraw.
                amount *= -1
            print(f'Amount {amount} dollar {trans_type} {date}')


Aqsa = Account('Aqsa', 1000)  # Creates an Account instance for Aqsa with opening balance 1000.

Aqsa.show()  # first baalcne show 1k
Aqsa.deposit(1000)  # Calls the deposit method: balance becomes 2000, transaction appended.
Aqsa.withdraw(200)  # Withdraws 200: balance becomes 1800, transaction appended (as -200).

John = Account('John', 3000)  # Creates another account with opening balance 3000.
John.show()
John.deposit(1000)  # Deposit 1000 for
John.withdraw(110)
John.show_trans()

# @staticmethod: The method doesn’t depend on the object (self) or class (cls).
# self.trans_list Each account object has a list called trans_list. This list stores all the transactions (deposits and withdrawals).
