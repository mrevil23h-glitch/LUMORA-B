import json
import os

DATABASE_FILE = "database/users.json"

def load_users():
    if not os.path.exists(DATABASE_FILE):
        return {}
    
    with open(DATABASE_FILE, "r", encoding="utf-8") as file:
        return json.load(file)


def save_users(users):
    os.makedirs("database", exist_ok=True)

    with open(DATABASE_FILE, "w", encoding="utf-8") as file:
        json.dump(users, file, indent=4, ensure_ascii=False)


def add_user(user_id, username):
    users = load_users()

    if str(user_id) not in users:
        users[str(user_id)] = {
            "username": username,
            "premium": False
        }
        save_users(users)

    return users
