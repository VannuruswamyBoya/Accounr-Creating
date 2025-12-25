accounts=[]

def create_account():
    name=input('Enter account holder name: ')
    acc_no=input('Enter your account number: ')
    balance=int(input('Enter initial balance: '))

    account={
        "name":name,
        "acc_no":acc_no,
        "balance":balance
        }
    accounts.append(account)
    print('Account Created successfuly')

    
def check_balance():
    acc_no=input('Enter account number: ')

    for acc in accounts:
        if acc["acc_no"]==acc_no:
            print('current balance: ', acc["balance"])
            return
    print('Account not found')
def deposit():
    acc_no=input('Enter account number: ')
    amount=int(input('Enter your deposit amount'))

    for acc in accounts:
        if acc["acc_no"]==acc_no:
            acc["balance"]+=amount
            print('Amount deposited successfully')
            print('Updated Balance: ',acc["balance"])

            return
    print('Account not found')
    

def withdraw():
    acc_no=input('Enter account number: ')
    amount=int(input('Enter withdraw amount: '))

    for acc in accounts:
        if acc["acc_no"]==acc_no:
            if acc["balance"]>=amount:
                acc["balance"]-=amount
                print('Please collect your cash')
                print('remaining balance: ',acc["balance"])

            else:
                print('Insufficient balance')

            return
        print('Account not found')

        
def view_accounts():
    if not accounts:
        print('No accounts available')
        return
    print('\n-----Account Details----')
    for acc in accounts:
        print("name:",acc["name"])
        print("Account No: ",acc["acc_no"])
        print("Balance: ",acc["balance"])
        print("--------------------")



def main():
    while True:
        print('\n======ATM======')
        print('1.Create Account')
        print('2.check Balance')
        print('3.Deposit')
        print('4.withdraw')
        print('5.View ALL Account')
        print('6.Exit')

        choice=input('Enter your choice: ')

        if choice=="1":
            create_account()
        elif choice=="2":
            check_balance()
        elif choice=="3":
            deposit()
        elif choice=="4":
            withdraw()
        elif choice=="5":
            view_accounts()
        elif choice=="6":
            print('Thank you for using ATM system')
            break
        else:
            print('Invalid choice,try again')


main()

















        



















    






















        
