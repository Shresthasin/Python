from Storage import all_acc
from ErrorHandling import AccountNotFoundError


def findAccountByAccountNumber(acc_number):
    for account in all_acc:
        if acc_number == account.acc_num:
            return account
    raise AccountNotFoundError(
        'Account not found with given account number, Try Again.')
