import csv
from utils.file_utils import load_data, save_data, TXN_FILE, DATA_DIR
from utils.validators import input_nonempty, input_decimal, valid_date

def add_transaction(user):
    txns = load_data(TXN_FILE)
    t_type = input("Type (income/expense): ").lower()
    while t_type not in ["income", "expense"]:
        t_type = input("Please type 'income' or 'expense': ").lower()
    amount = input_decimal("Amount: ")
    category = input_nonempty("Category: ")
    desc = input("Description (optional): ")
    date = valid_date("Date (YYYY-MM-DD): ")

    txn = {
        "transaction_id": f"TXN{len(txns)+1:03}",
        "user_id": user["user_id"],
        "type": t_type,
        "amount": amount,
        "category": category,
        "description": desc,
        "date": date
    }
    txns.append(txn)
    save_data(TXN_FILE, txns)
    print("Transaction added.")

def view_transactions(user):
    txns = [t for t in load_data(TXN_FILE) if t["user_id"] == user["user_id"]]
    if not txns:
        print("No transactions yet.")
        return
    print("\n--- Your Transactions ---")
    for t in txns:
        print(f"[{t['date']}] {t['category']} | {t['type']} | {t['amount']} | {t['description']}")

def delete_transaction(user):
    txns = load_data(TXN_FILE)
    user_txns = [t for t in txns if t["user_id"] == user["user_id"]]
    if not user_txns:
        print("No transactions to delete.")
        return
    view_transactions(user)
    tid = input("Enter Transaction ID to delete: ").strip()
    new_txns = [t for t in txns if not (t["user_id"] == user["user_id"] and t["transaction_id"] == tid)]
    if len(new_txns) == len(txns):
        print("ID not found.")
    else:
        save_data(TXN_FILE, new_txns)
        print("Transaction deleted.")

def edit_transaction(user):
    txns = load_data(TXN_FILE)
    view_transactions(user)
    tid = input("Enter Transaction ID to edit: ").strip()
    found = False
    for t in txns:
        if t["user_id"] == user["user_id"] and t["transaction_id"] == tid:
            found = True
            print("Leave blank to keep old value.")
            new_amount = input("New amount: ").strip()
            if new_amount:
                t["amount"] = float(new_amount)
            new_cat = input("New category: ").strip()
            if new_cat:
                t["category"] = new_cat
            new_desc = input("New description: ").strip()
            if new_desc:
                t["description"] = new_desc
    if found:
        save_data(TXN_FILE, txns)
        print(" Transaction updated.")
    else:
        print("ID not found.")

def export_csv(user):
    txns = [t for t in load_data(TXN_FILE) if t["user_id"] == user["user_id"]]
    if not txns:
        print("No transactions to export.")
        return
    file_path = f"{DATA_DIR}/{user['name']}_transactions.csv"
    with open(file_path, "w", newline="") as f:
        writer = csv.DictWriter(f, fieldnames=txns[0].keys())
        writer.writeheader()
        writer.writerows(txns)
    print(f" Exported to {file_path}")
