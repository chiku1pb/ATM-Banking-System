import tkinter as tk
from tkinter import messagebox, simpledialog
from bank_logic import deposit, withdraw, check_balance, get_transactions

def open_dashboard(account_no, user_name):
    root = tk.Tk()
    root.title("ATM Dashboard")
    root.geometry("480x420")
    root.configure(bg="white")
    root.resizable(False, False)

    # ---------------- Header ----------------
    header = tk.Label(
        root,
        text="STATE BANK OF INDIA",
        bg="#003366",
        fg="white",
        font=("Arial", 16, "bold"),
        pady=10
    )
    header.pack(fill="x")

    welcome = tk.Label(
        root,
        text=f"Welcome, {user_name}",
        bg="white",
        fg="#003366",
        font=("Arial", 12, "bold")
    )
    welcome.pack(pady=10)

    # ---------------- Functions ----------------
    def do_deposit():
        amount = simpledialog.askinteger("Deposit", "Enter amount to deposit")
        if amount is not None:
            success, msg = deposit(account_no, amount)
            if success:
                messagebox.showinfo("Success", msg)
            else:
                messagebox.showerror("Error", msg)

    def do_withdraw():
        amount = simpledialog.askinteger("Withdraw", "Enter amount to withdraw")
        if amount is not None:
            success, msg = withdraw(account_no, amount)
            if success:
                messagebox.showinfo("Success", msg)
            else:
                messagebox.showerror("Error", msg)

    def do_balance():
        bal = check_balance(account_no)
        messagebox.showinfo("Balance", f"Available Balance: ₹{bal}")

    def do_statement():
        transactions = get_transactions(account_no)
        if not transactions:
            messagebox.showinfo("Mini Statement", "No transactions found")
            return

        statement = ""
        for t in transactions:
            statement += f"{t['date']} | {t['type']} | ₹{t['amount']}\n"

        messagebox.showinfo("Mini Statement", statement)

    def logout():
        root.destroy()
        messagebox.showinfo("Logout", "Thank you for using SBI ATM")

    # ---------------- Buttons ----------------
    btn_frame = tk.Frame(root, bg="white")
    btn_frame.pack(pady=20)

    buttons = [
        ("Deposit", do_deposit),
        ("Withdraw", do_withdraw),
        ("Check Balance", do_balance),
        ("Mini Statement", do_statement),
        ("Logout", logout)
    ]

    for text, cmd in buttons:
        tk.Button(
            btn_frame,
            text=text,
            width=25,
            height=2,
            bg="#003366",
            fg="white",
            font=("Arial", 11, "bold"),
            command=cmd
        ).pack(pady=5)

    root.mainloop()
