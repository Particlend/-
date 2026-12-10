import json

def write_json(data, filename):
    with open(filename, 'w') as f:
        json.dump(data, f, ensure_ascii=False)

def read_json():
    with open("data.json", 'r') as f:
        return json.load(f)

def check_accaunt(username):
    data = read_json()
    for name, password in data.items():
        if name == username:
            return "Данный юзернейм уже существует, выберите другой!"
        else:
            return "Юзернейм доступен"

print(check_accaunt("sad"))