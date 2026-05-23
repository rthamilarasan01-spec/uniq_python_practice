class Bank:
    def __init__(self):
        self.bank_name = 'Indian Bank'
        self.branch_code = 1220
class Account(Bank):
    def __init__(self):
        Bank.__init__(self)
        self.account_name = 'tamil'
        self.account_number = '122001'
        self.account_type = 'savings'
        self.__balance = 10000
    def deposit(self):
        try:
            self.amount = float(input('Enter amount to deposit: '))
            self.__balance +=  self.amount
        except ValueError:
            print('Invalid amount.')
        print('Deposit successful.')
    def withdraw(self,):
        try:
            self.amount = float(input('Enter amount to withdraw: '))
        except ValueError:
            print('Invalid amount.')
        if self.amount < self.__balance:
            self.__balance -= self.amount
            print('Withdraw successful.')
        else:
            print('Insufficient balance.')
    def print_balance(self):
        print('Account Number:',self.account_number)
        print('Name:',self.account_name)
        print('Your Balance is :',self.__balance)
bank = Account()
print('Welcome to', bank.bank_name)
choice=0
while True:
    print('Choose an option:')
    print('1. Deposit')
    print('2. Withdraw')
    print('3.Check Balance')
    print('4. Exit')
    try:
        choice = int(input('>>>'))
    except ValueError:
        print('Please enter a valid choice.')
        continue
    if choice == 1:
        bank.deposit()
    elif choice == 2:
        bank.withdraw()
    elif choice == 3:
        bank.print_balance()
    elif choice == 4:
        print('Thank you!')
        break
    else:
        print('Please enter a valid choice.')
        continue
