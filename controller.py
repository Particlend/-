import json

baned_sim = {
    " ", "!", "@", "#", "$", "%", "^", "&", "*", "(", ")",
    "+", "=", "{", "}", "[", "]", "|", "\\", ":", ";", "\"",
    "'", "<", ">", ",", "?", "/", "~", "`", "§", "±", "№"
}

def write_json(data, filename):
    with open(filename, 'w') as f:
        json.dump(data, f, ensure_ascii=False)

def read_json():
    with open("data.json", 'r') as f:
        return json.load(f)

def check_acc(username, password):
    if set(username) == baned_sim:
        return False
    elif not (3 <= len(username) <= 20):
        return False

check_acc("123", "kksl")

check_acc("", "kksl")
