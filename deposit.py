import utils

def deposit():
    deposit_amount = int(input("Enter deposit amount = "))
    print("Amount has been deposited")
    utils.balance += deposit_amount
    utils.bank_statement.append(f'deposit amount = {deposit_amount},balance = {utils.balance}')
