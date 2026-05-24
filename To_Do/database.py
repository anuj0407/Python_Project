import json
import os

file_path = 'tasks.json'
users_file_path = 'users.json'

# Users load data
def user_load_data()->dict:
    if not os.path.exists(users_file_path):
        with open (users_file_path,'w') as f:
            json.dump({},f)
        return {}
    with open(users_file_path,'r') as f:
        return json.load(f)
    
# Users save data
def user_save_data(data: dict):
    with open(users_file_path,'w') as f:
        json.dump(data, f, indent=4)

# Task load data
def load_data() -> dict:
    if not os.path.exists(file_path):
        with open(file_path, 'w') as f:
            json.dump({}, f)
        return {}
    with open(file_path, 'r') as f:
        return json.load(f)

# Task save data
def save_data(data: dict):
    with open(file_path, 'w') as f:
        json.dump(data, f, indent=4)
