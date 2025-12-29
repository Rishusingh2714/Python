#Create Account class with 2 attributes - balance & account no. Create methods for debit,credit & printing the balance.
class Account:
    def __init__(self,bal,acc):
        self.balance = bal
        self.account_no = acc

    def get_balance(self):
        return self.balance

    def debit(self,amount):
        self.balance -= amount 
        print("Rs.", amount,"was debited from your account")
        print("Total balance =", self.get_balance())
    def credit(self,amount):
        self.balance += amount
        print("Rs.", amount,"was credited to your account")
        print("Total balance =", self.get_balance())
acc1 = Account(10000,1234)
print(acc1.balance)
acc1.credit(10000)
acc1.debit(30000)
