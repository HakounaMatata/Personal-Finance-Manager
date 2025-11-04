from core.user_manager import register_user, login_user
from core.transaction_manager import (
    add_transaction,
    view_transactions,
    edit_transaction,
    delete_transaction,
    export_csv,
)
from core.reports import dashboard_summary, monthly_report, category_breakdown, ascii_chart
from core.goals import set_savings_goal, set_monthly_budget
from utils.file_utils import backup_data

def user_menu(user):
    while True:
        print(f"\n--- Welcome {user['name']} ---")
        print("1. Add Transaction")
        print("2. View Transactions")
        print("3. Edit Transaction")
        print("4. Delete Transaction")
        print("5. Dashboard Summary")
        print("6. Monthly Report")
        print("7. Category Breakdown")
        print("8. Set Savings Goal")
        print("9. Set Monthly Budget")
        print("10. ASCII Chart")
        print("11. Export CSV")
        print("12. Backup Data")
        print("13. Logout")
        choice = input("Choose: ").strip()

        if choice == "1": add_transaction(user)
        elif choice == "2": view_transactions(user)
        elif choice == "3": edit_transaction(user)
        elif choice == "4": delete_transaction(user)
        elif choice == "5": dashboard_summary(user)
        elif choice == "6": monthly_report(user)
        elif choice == "7": category_breakdown(user)
        elif choice == "8": set_savings_goal(user)
        elif choice == "9": set_monthly_budget(user)
        elif choice == "10": ascii_chart(user)
        elif choice == "11": export_csv(user)
        elif choice == "12": backup_data()
        elif choice == "13": break
        else: print("⚠️ Invalid choice.")

def main():
    current_user = None
    while True:
        print("\n=== Personal Finance Manager ===")
        print("1. Login")
        print("2. Register")
        print("3. Exit")
        choice = input("Choose: ").strip()

        if choice == "1": current_user = login_user()
        elif choice == "2": current_user = register_user()
        elif choice == "3":
            print("👋 Goodbye!")
            break
        else:
            print("⚠️ Invalid choice.")

        if current_user:
            user_menu(current_user)

if __name__ == "__main__":
    main()
