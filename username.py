balance = 50000
while True:
    username=input("enter your username=")
    pin=int(input("enter your pin="))
    if username=="hdfc" and pin==1234:
        print("login success")
        print("welcome to hdfc")
        while True:
            print("please select below choices=")
            print("1.credit 2.debit 3.mini statement 5.quit")
            choice=int(input("enter choice="))
            if choice==1:
                print("your choice is credit")
                credit_amount=int(input("enter your amount="))
                print("account_no is credited with",credit_amount)
                balance += credit_amount
                print("Total balance=rupees", balance)
            elif choice==2:
                print("your choice is debit")
                debit_amount=int(input("enter your amount="))
                if debit_amount > balance:
                    print("insufficient balance")
                else:
                   print("account_no is debited with",debit_amount)
                   balance -= debit_amount
                   print("Total balance=rupees", balance)

            elif choice==3:
                print("your choice is mini statement",balance)
            elif choice==4:
                     break
    else:
        print("login failed")


