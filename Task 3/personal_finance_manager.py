import sqlite3
import matplotlib.pyplot as plt
import pandas as pd
from datetime import datetime

# ---------------- DATABASE SETUP ---------------- #
conn = sqlite3.connect("finance.db")
cursor = conn.cursor()

cursor.execute("""
CREATE TABLE IF NOT EXISTS transactions (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    type TEXT,
    category TEXT,
    amount REAL,
    date TEXT,
    description TEXT
)
""")
conn.commit()


# ---------------- FUNCTIONS ---------------- #
def add_transaction(t_type, category, amount, description=""):
    date = datetime.now().strftime("%Y-%m-%d")
    cursor.execute("""
        INSERT INTO transactions (type, category, amount, date, description)
        VALUES (?, ?, ?, ?, ?)
    """, (t_type, category, amount, date, description))
    conn.commit()
    print("Transaction added successfully ✅")


def view_transactions():
    df = pd.read_sql_query("SELECT * FROM transactions", conn)
    print("\n--- All Transactions ---")
    print(df if not df.empty else "No records found")


def monthly_summary():
    df = pd.read_sql_query("SELECT * FROM transactions", conn)
    if df.empty:
        print("No data available")
        return

    income = df[df["type"] == "Income"]["amount"].sum()
    expense = df[df["type"] == "Expense"]["amount"].sum()

    print("\n--- Monthly Summary ---")
    print(f"Total Income  : ₹{income}")
    print(f"Total Expense : ₹{expense}")
    print(f"Savings       : ₹{income - expense}")


def visualize_expenses():
    df = pd.read_sql_query("""
        SELECT category, SUM(amount) as total
        FROM transactions
        WHERE type='Expense'
        GROUP BY category
    """, conn)

    if df.empty:
        print("No expense data available")
        return

    plt.figure()
    plt.pie(df["total"], labels=df["category"], autopct="%1.1f%%")
    plt.title("Expense Distribution")
    plt.show()


def recommendations():
    df = pd.read_sql_query("SELECT * FROM transactions", conn)
    if df.empty:
        print("No data available")
        return

    income = df[df["type"] == "Income"]["amount"].sum()
    expense = df[df["type"] == "Expense"]["amount"].sum()

    print("\n--- Financial Recommendations ---")

    if expense > income:
        print("⚠️ You are spending more than your income. Reduce unnecessary expenses.")
    elif expense > income * 0.7:
        print("⚠️ Expenses are high. Try saving at least 30% of your income.")
    else:
        print("✅ Good financial health. Keep saving!")


# ---------------- MENU ---------------- #
def menu():
    while True:
        print("\n=== Personal Finance Manager ===")
        print("1. Add Income")
        print("2. Add Expense")
        print("3. View Transactions")
        print("4. Monthly Summary")
        print("5. Expense Visualization")
        print("6. Financial Recommendations")
        print("7. Exit")

        choice = input("Choose an option: ")

        if choice == "1":
            amt = float(input("Enter income amount: "))
            add_transaction("Income", "Income", amt)

        elif choice == "2":
            category = input("Enter expense category (Food, Rent, Travel, etc): ")
            amt = float(input("Enter expense amount: "))
            add_transaction("Expense", category, amt)

        elif choice == "3":
            view_transactions()

        elif choice == "4":
            monthly_summary()

        elif choice == "5":
            visualize_expenses()

        elif choice == "6":
            recommendations()

        elif choice == "7":
            print("Exiting... Goodbye 👋")
            break

        else:
            print("Invalid choice")


# ---------------- RUN APP ---------------- #
if __name__ == "__main__":
    menu()
