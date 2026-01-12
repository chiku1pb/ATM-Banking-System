import json

DATA_FILE = "data/accounts.json"
MAX_ATTEMPTS = 3


def load_accounts():
    with open(DATA_FILE, "r") as file:
        return json.load(file)


def save_accounts(accounts):
    with open(DATA_FILE, "w") as file:
        json.dump(accounts, file, indent=4)


def authenticate(account_no, pin):
    accounts = load_accounts()

    if account_no not in accounts:
        return False, "Account not found"

    account = accounts[account_no]

    if account["locked"]:
        return False, "Account is locked. Contact bank."

    if pin == account["pin"]:
        account["attempts"] = 0
        save_accounts(accounts)
        return True, account["name"]

    else:
        account["attempts"] += 1

        if account["attempts"] >= MAX_ATTEMPTS:
            account["locked"] = True
            save_accounts(accounts)
            return False, "Account locked due to 3 failed attempts"

        save_accounts(accounts)
        remaining = MAX_ATTEMPTS - account["attempts"]
        return False, f"Incorrect PIN. Attempts left: {remaining}"
