from utils.file_utils import load_data, TXN_FILE
from utils.validators import input_nonempty

def dashboard_summary(user):
    txns = [t for t in load_data(TXN_FILE) if t["user_id"] == user["user_id"]]
    income = sum(t["amount"] for t in txns if t["type"] == "income")
    expense = sum(t["amount"] for t in txns if t["type"] == "expense")
    balance = income - expense
    print("\n--- Dashboard ---")
    print(f"Total Income: {income} {user['currency']}")
    print(f"Total Expense: {expense} {user['currency']}")
    print(f"Balance: {balance} {user['currency']}")
    if user["goal"] > 0:
        progress = (balance / user["goal"]) * 100
        print(f"Savings Goal Progress: {progress:.1f}% of {user['goal']} {user['currency']}")

def monthly_report(user):
    txns = [t for t in load_data(TXN_FILE) if t["user_id"] == user["user_id"]]
    month = input_nonempty("Enter month (YYYY-MM): ")
    month_txns = [t for t in txns if t["date"].startswith(month)]
    if not month_txns:
        print("No transactions for this month.")
        return
    print(f"\n--- Report for {month} ---")
    for t in month_txns:
        print(f"{t['date']} - {t['category']} - {t['type']} - {t['amount']}")
    total = sum(t["amount"] for t in month_txns)
    print(f"Total: {total}")

def category_breakdown(user):
    txns = [t for t in load_data(TXN_FILE) if t["user_id"] == user["user_id"]]
    categories = {}
    for t in txns:
        categories[t["category"]] = categories.get(t["category"], 0) + t["amount"]
    print("\n--- Category Breakdown ---")
    for cat, amt in categories.items():
        print(f"{cat}: {amt}")

def ascii_chart(user):
    txns = [t for t in load_data(TXN_FILE) if t["user_id"] == user["user_id"]]
    income = sum(t["amount"] for t in txns if t["type"] == "income")
    expense = sum(t["amount"] for t in txns if t["type"] == "expense")
    print("\n--- ASCII Chart ---")
    print("Income : " + "#" * int(income / 10))
    print("Expense: " + "#" * int(expense / 10))
