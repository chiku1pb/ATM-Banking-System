# 🏦 ATM Banking System (Python GUI)

A **desktop-based ATM Banking System** built using **Python and Tkinter**, designed with an **Indian bank / government-style interface** (inspired by SBI, HDFC ATMs).
This project simulates real ATM functionalities such as authentication, deposits, withdrawals, balance enquiry, mini statement, and receipt generation.

This is created as a **first professional GitHub project** and is suitable for showcasing on **LinkedIn & resumes**.

---

## 🚀 Features

### 🔐 Authentication

* Account Number & PIN login
* Masked PIN input
* 3 wrong attempts → account locked
* Persistent login data using JSON

### 💰 Banking Operations

* Deposit money
* Withdraw money (with balance check)
* Check available balance

### 🧾 Transactions

* Mini statement (last 5 transactions)
* Automatic receipt generation after deposit/withdraw
* Receipts saved as `.txt` files

### 💾 Data Handling

* JSON-based persistent storage
* Transaction history with date & time

### 🖥 User Interface

* Tkinter GUI
* Indian banking / government portal style
* Clean, simple, and professional layout

---

## 🛠 Tech Stack

* **Python 3.10+**
* **Tkinter** – GUI
* **JSON** – Data storage
* **datetime, os** – Utilities

---

## 📁 Project Structure

```
ATM-Banking-System/
│
├── main.py              # Entry point of application
├── atm_gui.py           # Login GUI
├── dashboard.py         # ATM dashboard (post-login)
├── bank_logic.py        # Core banking logic
├── auth.py              # Authentication & security
│
├── data/
│   └── accounts.json    # Account data storage
│
├── receipts/            # Generated transaction receipts
│
├── README.md
└── requirements.txt
```

---

## ▶️ How to Run the Project

### 1️⃣ Clone the Repository

```bash
git clone https://github.com/your-username/ATM-Banking-System.git
cd ATM-Banking-System
```

### 2️⃣ Run the Application

```bash
python main.py
```

> Make sure Python is added to PATH.

---

## 🧪 Sample Test Account

```text
Account Number: 1001001
PIN           : 1234
```

(You can modify or add more accounts in `data/accounts.json`)

---

## 🧾 Sample Receipt Output

```
STATE BANK OF INDIA
ATM TRANSACTION RECEIPT
------------------------------
Account No : XXXX1001
Transaction: Withdraw
Amount     : ₹2000
Balance    : ₹8000
Date & Time: 12-01-2026 19:45:10
------------------------------
Thank you for banking with SBI
```

---

## 🧠 Learning Outcomes

* GUI development using Tkinter
* File handling with JSON
* Modular project structure
* Authentication & security basics
* Handling Unicode encoding issues (₹ symbol)

---

## 🔮 Future Enhancements

* SQLite / MySQL database integration
* PIN hashing using `hashlib`
* Admin panel
* Auto logout on inactivity
* Printable PDF receipts

---

## 👨‍💻 Author

**Tushar**
Aspiring Software Engineer | Python Developer

---

## ⭐ Support

If you like this project:

* ⭐ Star the repository
* 🍴 Fork it
* 💬 Share feedback

---

**Made with ❤️ using Python**
