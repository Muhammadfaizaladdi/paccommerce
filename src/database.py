import json

PATH_FILE = './data/users.json'

def load_users(db_path=PATH_FILE):
    with open(db_path, 'r') as file:
        data = json.load(file)
        return data
    
def save_users(data, db_path=PATH_FILE):
    with open(db_path, 'w') as file:
        json.dump(data, file)


def add_user(username, tier, db_path=PATH_FILE):
    users = load_users(db_path)
    users[username] = tier
    save_users(users, db_path)

def get_user(username, db_path=PATH_FILE):
    users = load_users(db_path)
    return users.get(username, None)