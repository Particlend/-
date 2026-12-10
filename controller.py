import json

baned_sim = {
    " ", "!", "@", "#", "$", "%", "^", "&", "*", "(", ")",
    "+", "=", "{", "}", "[", "]", "|", "\\", ":", ";", "\"",
    "'", "<", ">", ",", "?", "/", "~", "`", "§", "±", "№"
}

def write_json(data):
    with open("data.json", 'w', encoding="utf-8") as f:
        json.dump(data, f, ensure_ascii=False, indent=4)

def read_json():
    with open("data.json", 'r', encoding="utf-8") as f:
        return json.load(f)

def check_user():
    username = input("Введите юзернейм: ")
    data = read_json()

    if set(username) == baned_sim:
        return False
    elif not (3 <= len(username) <= 20):
        return False

    for username, password in data.items():
        if username == username:
            return False

    return username

def check_password():
    password = input("Введите пароль: ")

    if not (8 <= len(password) <= 20):
        return False
    else:
        return password

def registration():
    data = read_json()

    input_username = check_user()
    input_password = check_password()



def login():
    input_username = check_user()
    input_password = check_password()

    data = read_json()

    if not input_username in data:
        return "Пользователь не найден"
    else:
        if data



