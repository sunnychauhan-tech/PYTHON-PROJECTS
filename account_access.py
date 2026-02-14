accno=int(input("please enter your account number here: "))

if (accno==123456):
    print("!!!...WELCOME...!!!")

    class Accounts:
        def __init__(self,balance,accountno):
            self.balance=balance
            self.accountno=accountno
    

        def credit(self,amount):
            self.balance+=amount
            print(amount ,"was credited")
            print("Remaining balance in your account is = ",self.get_balance())
    
        def debit(self,amount):
            self.balance-=amount
            print(amount ,"was debited")
            print("Remaining balance in your account is = ",self.get_balance())

        def get_balance(self):
            return self.balance


#         accounts = {
#      123456: Accounts(...),
#      987654: Accounts(...),
#      555555: Accounts(...)
# 
    acc1=Accounts(150000, 123456)
    acc1.debit(int(input("please enter amount you want to debit: ")))
    acc1.credit(int(input("please enter amount IF you want to credit: ")))

    


else:
    print("unidentified details")
