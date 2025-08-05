class BankAccount() :
    def __init__(self,name,account_no,ifsc_code,balence = 0) :
        self.name = name
        self.account_no = account_no
        self.ifsc_code = ifsc_code
        self.balence = balence
    def deposit(self,amount) :
        if amount > 0 :
            self.balence += amount
            return f"\nDepositted amont is ${amount}.\nBalence is ${self.balence}."
        else:
            return "\nInvalied amount deposit!!!"
    def withdraw(self,amount) :
        if 0 < amount < self.balence :
            self.balence -= amount
            return f"\nWithdraw amount is ${amount}.\nBalence is ${self.balence}."
        else:
            return "\nInsufficient funds!!! or Invaleid withdrae amount !!!"
    def balence_enquiry(self) :
        return f"\nAccount Holder : {self.name}.\nAccount number : {self.account_no}.\nIFSC code      : {self.ifsc_code}.\nBalence        : ${self.balence}."

bank = BankAccount("GOPI ANEM" , "123456789" , "IFO655558" , 1000)
print(bank.balence_enquiry())
print(bank.withdraw(500))
print(bank.deposit(10000))
print(bank.withdraw(500))