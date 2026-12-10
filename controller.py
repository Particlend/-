import json

def write_json(data, filename):
    with open(filename, 'w') as f:
        json.dump(data, f, ensure_ascii=False)

def read_json(filename):
    with open(filename, 'r') as f:
        return json.load(f)

def check_accaunt(accaunt, type):
