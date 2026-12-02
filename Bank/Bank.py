import random
from ErrorHandling import DepositError, WithdrawError


class Bank:
    def __init__(self, name, initial_blc, job):
        self.name = name
        self.initial_blc = initial_blc
        self.job = job
        self.acc_num = self.name[1:3] + \
            ''.join(str(random.randint(0, 9))for i in range(16))

    def deposit(self, amount):
        if amount > 100:
            initial_blc += amount
            print(f'Rs{amount} deposited to A/c {self.acc_num}')
        else:
            raise DepositError('Deposit must be more than Rs100')

    def withdraw(self, amount):
        if amount < self.initial_blc:
            initial_blc -= amount
            print(f'Rs{amount} withdrawn from A/c {self.acc_num}')
        else:
            raise WithdrawError('Insufficient Balance')

    def userDetails(self):
        print(f'Name : {self.name}')
        print(f'Account Number  : {self.acc_num}')
        print(f'Initial Balance : {self.initial_blc}')
        print(f'Job : {self.job}')
