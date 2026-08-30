class Bankaccount:
    def __init__(self,name,balance):
        self.name=name
        self.balance=balance
    def display(self):
        print("Account Holder:",self.name)
        print("Balance:",self.balance)
    def deposit(self,amount):
        self.balance+=amount
        print("Amount deposited:",amount)
    def withdraw(self,amount):
        if(amount<=self.balance):
            self.balance-=amount
            print("Amount Withdrawn:",amount)
        else:
            print("Insuffficent Balance")

name=input("Enter account holder name :")
balance=float(input("Enter initial balance:"))
bank=Bankaccount(name,balance)
bank.display()
deposit=float(input("Enter your deposit amount:"))
bank.deposit(deposit)
withdraw=float(input("Enter wirhdrawal amount:"))
bank.withdraw(withdraw)
bank.display()