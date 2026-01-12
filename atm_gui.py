import tkinter as tk
from tkinter import messagebox
from auth import authenticate


def start_app():

    # -------------------------------
    # Main Window
    # -------------------------------
    root = tk.Tk()
    root.title("ATM Banking System")
    root.geometry("420x350")
    root.configure(bg="white")
    root.resizable(False, False)

    # -------------------------------
    # Header (Bank Style)
    # -------------------------------
    header = tk.Label(
        root,
        text="SAHI SALAMAT BANK",
        bg="#003366",
        fg="white",
        font=("Arial", 16, "bold"),
        pady=10
    )
    header.pack(fill="x")

    sub_header = tk.Label(
        root,
        text="ATM Banking System",
        bg="white",
        fg="#003366",
        font=("Arial", 11)
    )
    sub_header.pack(pady=10)

    # -------------------------------
    # Login Frame
    # -------------------------------
    frame = tk.Frame(root, bg="white")
    frame.pack(pady=20)

    # Account Number
    tk.Label(
        frame,
        text="Account Number",
        bg="white",
        font=("Arial", 11)
    ).grid(row=0, column=0, sticky="w", pady=5)

    account_entry = tk.Entry(frame, font=("Arial", 11), width=25)
    account_entry.grid(row=1, column=0, pady=5)

    # PIN
    tk.Label(
        frame,
        text="PIN",
        bg="white",
        font=("Arial", 11)
    ).grid(row=2, column=0, sticky="w", pady=5)

    pin_entry = tk.Entry(frame, font=("Arial", 11), width=25, show="*")
    pin_entry.grid(row=3, column=0, pady=5)

    # -------------------------------
    # Login Function
    # -------------------------------
    def login():
        account_no = account_entry.get().strip()
        pin = pin_entry.get().strip()

        if not account_no or not pin:
            messagebox.showerror("Error", "Please enter Account Number and PIN")
            return

        success, message = authenticate(account_no, pin)

        if success:
            root.destroy()
            from dashboard import open_dashboard
            open_dashboard(account_no, message)
        else:
            messagebox.showerror("Login Failed", message)

    # -------------------------------
    # Buttons
    # -------------------------------
    login_btn = tk.Button(
        root,
        text="LOGIN",
        width=20,
        bg="#003366",
        fg="white",
        font=("Arial", 11, "bold"),
        command=login
    )
    login_btn.pack(pady=10)

    exit_btn = tk.Button(
        root,
        text="EXIT",
        width=20,
        bg="gray",
        fg="white",
        font=("Arial", 10),
        command=root.quit
    )
    exit_btn.pack()

    # -------------------------------
    # Footer
    # -------------------------------
    footer = tk.Label(
        root,
        text="© 2026 Sahi Salamat Bank",
        bg="white",
        fg="gray",
        font=("Arial", 8)
    )
    footer.pack(side="bottom", pady=5)

    root.mainloop()
