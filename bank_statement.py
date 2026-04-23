import utils

def bank_stmnt():
    if len(utils.bank_statement)==0:
        print("-----No Transaction Recorded------")
    else:
        print("----Transaction Record of Your AXIS Account-----")
        print(utils.bank_statement)