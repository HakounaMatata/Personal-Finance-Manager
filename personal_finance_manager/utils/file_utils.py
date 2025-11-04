import json
import os
from shutil import copy2

DATA_DIR = "data"
USERS_FILE = os.path.join(DATA_DIR, "users.json")
TXN_FILE = os.path.join(DATA_DIR, "transactions.json")
BACKUP_DIR = os.path.join(DATA_DIR, "backup")

os.makedirs(DATA_DIR, exist_ok=True)
os.makedirs(BACKUP_DIR, exist_ok=True)
for f in [USERS_FILE, TXN_FILE]:
    if not os.path.exists(f):
        with open(f, "w") as file:
            json.dump([], file, indent=2)

def load_data(file):
    try:
        with open(file, "r") as f:
            return json.load(f)
    except json.JSONDecodeError:
        return []

def save_data(file, data):
    with open(file, "w") as f:
        json.dump(data, f, indent=2)

def backup_data():
    copy2(USERS_FILE, BACKUP_DIR)
    copy2(TXN_FILE, BACKUP_DIR)
    print("✅ Backup created in /data/backup")
