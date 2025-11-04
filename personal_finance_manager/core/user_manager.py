from utils.file_utils import load_data, save_data, USERS_FILE
from utils.validators import input_nonempty, input_decimal

def register_user():
    users = load_data(USERS_FILE)
    name = input_nonempty("Username: ")
    password = input_nonempty("Password: ")

    if any(u["name"].lower() == name.lower() for u in users):
        print("Username already exists!")
        return None

    user = {
        "user_id": str(len(users) + 1),
        "name": name,
        "password": password,
        "currency": "USD",
        "budget": 0.0,
        "goal": 0.0
    }
    users.append(user)
    save_data(USERS_FILE, users)
    print("Registration successful!")
    return user

def login_user():
    users = load_data(USERS_FILE)
    name = input_nonempty("Username: ")
    password = input_nonempty("Password: ")
    for u in users:
        if u["name"].lower() == name.lower() and u["password"] == password:
            print(f"Welcome back, {u['name']}!")
            return u
    print("Invalid username or password.")
    return None

def update_user_goal(user, value, key):
    users = load_data(USERS_FILE)
    for u in users:
        if u["user_id"] == user["user_id"]:
            u[key] = value
    save_data(USERS_FILE, users)
