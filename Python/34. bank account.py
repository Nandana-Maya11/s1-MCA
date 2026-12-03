class BankAccount:
    def __init__(self, acc_no, name, acc_type, balance):
        self.acc_no = acc_no
        self.name = name
        self.acc_type = acc_type
        self.balance = balance

    def deposit(self, amount):
        self.balance += amount
        print("Amount deposited:", amount)

    def withdraw(self, amount):
        if amount <= self.balance:
            self.balance -= amount
            print("Amount withdrawn:", amount)
        else:
            print("Insufficient balance")

    def display(self):
        print("Account Number:", self.acc_no)
        print("Name:", self.name)
        print("Account Type:", self.acc_type)
        print("Balance:", self.balance)


accno = int(input("Enter Account Number: "))
name = input("Enter Account Holder Name: ")
acctype = input("Enter Account Type (Savings/Current): ")
bal = float(input("Enter Initial Balance: "))

s1 = BankAccount(accno, name, acctype, bal)

s1.display()

deposit_amount = float(input("\nEnter amount to deposit: "))
s1.deposit(deposit_amount)
print("Balance after deposit:", s1.balance)

withdraw_amount = float(input("\nEnter amount to withdraw: "))
s1.withdraw(withdraw_amount)
print("Balance after withdraw:", s1.balance)
