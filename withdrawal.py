import utils

def withdrawal():
    amount = int(input("Enter amount :"))
    if amount > utils.balance:
        print("No sufficient balance")
    elif amount <= utils.balance:
        print("Please collect your cash")
        utils.balance -= amount
        utils.bank_statement.append(f'withdrawal = {amount},balance = {utils.balance}')
        