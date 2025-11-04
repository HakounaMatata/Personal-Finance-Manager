from datetime import datetime
from decimal import Decimal

def input_nonempty(prompt):
    val = input(prompt).strip()
    while not val:
        print("Input cannot be empty!")
        val = input(prompt).strip()
    return val

def input_decimal(prompt):
    while True:
        val = input(prompt).strip()
        try:
            num = Decimal(val)
            if num < 0:
                print("Must be positive!")
            else:
                return float(num)
        except:
            print("Please enter a valid number (e.g., 100.50).")

def valid_date(prompt):
    date_str = input(prompt).strip()
    try:
        datetime.strptime(date_str, "%Y-%m-%d")
        return date_str
    except ValueError:
        print("Invalid date format. Using today instead.")
        return datetime.now().strftime("%Y-%m-%d")
