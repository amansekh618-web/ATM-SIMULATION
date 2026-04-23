import utils
from balance_check import check_balance
from withdrawal import withdrawal
from deposit import deposit
from bank_statement import bank_stmnt

def mainatm():
    print("----Welcome to AXIS ATM------")
    pin = int(input("enter the PIN : "))
    if pin == utils.PIN:
        while True:
            print(":: MENU ::")
            print("1. Check Balance")
            print("2.Withdraw Amount")
            print("3. Deposit Amount")
            print("4.Check Bank Statement")
            print("5. Exit ")

            choice = input("Enter The Option :: ")

            if choice == "1":
                check_balance()
            elif choice == "2":
                withdrawal()
            elif choice =="3":
                deposit()
            elif choice == "4":
                bank_stmnt()
            elif choice == "5":
                print("----THANK YOU----")
                print("Visit Again")
                break
    else:
        print("Wrong PIN !!")
        print("Enter Again")

mainatm()