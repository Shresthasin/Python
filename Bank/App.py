from Bank import Bank
from Storage import all_acc
from Function import findAccountByAccountNumber
from ErrorHandling import DepositError, WithdrawError, AccountNotFoundError


def Bank_app():

    while True:
        print('Welcome to Bank Application')
        print('1. Create Account')
        print('2. Deposit Amount')
        print('3. Withdraw Amount')
        print('4. User Details')
        print('5. Exit')
        try:
            choice = int(input('Enter your choice(1-5):'))
        # Creating an Account
            if choice == 1:
                yn = input('Do you wish to create an account? (Yes/No): ')
                if yn.lower() == 'yes':
                    name = input('Enter account holder name: ')
                    balance = int(input('Enter initial balance to deposit: '))
                    job = input('Enter your job position: ')
                    b = Bank(name, balance, job)
                    all_acc.append(b)
                    print(
                        f'Account created with name {name} and A/C no.{b.acc_num} with blc of Rs{balance}')
                    print()
                else:
                    print('Continue with transaction')
                    print()
        # Depositing to Account
            elif choice == 2:
                yn = input('Do you wish to Deposit amount? (Yes/No): ')
                if yn.lower() == 'yes':
                    acc_num = input('Enter your Account number: ')
                    try:
                        find_acc = findAccountByAccountNumber(acc_num)
                        if find_acc:
                            amount = int(
                                input('Enter the amoount you want to deposit: '))
                            find_acc.deposit(amount)
                            print()
                    except DepositError as de:
                        print(de)
                        print()
                    except ValueError as ve:
                        print(ve)
                        print()
                    except AccountNotFoundError as anfe:
                        print(anfe)
                        print()
                else:
                    print('Continue with transaction')
                    print()
        # Withdrawing from Account
            elif choice == 3:
                yn = input('Do you wish to Withdraw amount? (Yes/No): ')
                if yn.lower() == 'yes':
                    acc_num = input('Enter your Account number: ')
                    try:
                        find_acc = findAccountByAccountNumber(acc_num)
                        if find_acc:
                            amount = int(
                                input('Enter the amoount you want to deposit: '))
                            find_acc.withdraw(amount)
                            print()
                    except DepositError as de:
                        print(de)
                        print()
                    except ValueError as ve:
                        print(ve)
                        print()
                    except AccountNotFoundError as anfe:
                        print(anfe)
                        print()

                else:
                    print('Continue with transaction')
                    print()
        # User details
            elif choice == 4:
                yn = input('Do you wish to view Account Details? (Yes/No): ')
                if yn.lower() == 'yes':
                    acc_num = input('Enter your Account number: ')
                    try:
                        find_acc = findAccountByAccountNumber(acc_num)
                        if find_acc:
                            find_acc.userDetails()
                            print()
                    except AccountNotFoundError as anfe:
                        print(anfe)
                        print()
                else:
                    print('Continue with transaction')
                    print()
        # Ending app
            elif choice == 5:
                print('Thank you for choosing us')
                print()
                break
            else:
                print('Invalid choice')
                print()
        except ValueError as ve:
            print(ve)
            print()
