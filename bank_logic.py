import os
import json
from datetime import datetime

DATE_FILE="data/accounts.json"

def load_accounts():
    """load all accounts data from JSON file"""
    with open(DATE_FILE, "r") as file:
        return json.load(file)
    


def save_accounts(accounts):
    """save account data back to JSON file"""
    with open(DATE_FILE,"w") as file:
        json.dump(accounts, file,indent=4)


def check_balance(account_no):
    accounts=load_accounts()
    return accounts[account_no]["balance"]




def deposit(account_no, amount):
    accounts= load_accounts()
    if amount<=0:
        return False,"invalid deposit amount"
    
    accounts[account_no]["balance"]+=amount


    accounts[account_no]["transactions"].append({
        "type":"deposit",
        "amount":amount,
        "date":datetime.now().strftime("%d-%m-%y %H:%M:%S")
    })
    balance=accounts[account_no]["balance"]
    generate_receipt(account_no,"Deposit",amount,balance)
    save_accounts(accounts)
    return True, "Deposit successful.Receipt generated."



def withdraw(account_no, amount):
    accounts=load_accounts()

    if amount<=0:
        return False, "Invalid withdraw amount"
    
    if accounts[account_no]["balance"]<amount:
        return False, "Insufficient balance"
    

    accounts[account_no]["balance"]-=amount

    accounts[account_no]["transactions"].append({
        "type": "Withdraw",
        "amount": amount,
        "date": datetime.now().strftime("%d-%m-%Y %H:%M:%S")
    })
    balance=accounts[account_no]["balance"]
    generate_receipt(account_no, "Withdraw", amount, balance)
    save_accounts(accounts)
    return True, "Withdrawal successful.reciept generated."


def get_transactions(account_no, limit=5):
    accounts = load_accounts()
    return accounts[account_no]["transactions"][-limit:]



def generate_receipt(account_no, txn_type, amount, balance):
    if not os.path.exists("receipts"):
        os.makedirs("receipts")

    filename = f"receipts/receipt_{account_no}_{datetime.now().strftime('%Y%m%d_%H%M%S')}.txt"

    with open(filename, "w",encoding="utf-8") as file:
        file.write("SAHI SALAMAT BANK\n")
        file.write("ATM TRANSACTION RECEIPT\n")
        file.write("-" * 30 + "\n")
        file.write(f"Account No : XXXX{account_no[-4:]}\n")
        file.write(f"Transaction: {txn_type}\n")
        file.write(f"Amount     : ₹{amount}\n")
        file.write(f"Balance    : ₹{balance}\n")
        file.write(f"Date & Time: {datetime.now().strftime('%d-%m-%Y %H:%M:%S')}\n")
        file.write("-" * 30 + "\n")
        file.write("Thank you for banking with SSB\n")
