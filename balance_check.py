import utils

def check_balance():
    if utils.balance == 0:
        print("No money available")
    else:
        print("Available balance ",utils.balance)
        