import json

def get_json_dict(json_file_name):
    with open(json_file_name, 'r') as f:
        data = json.load(f)
        return data

print(type(get_json_dict("starships.json")[0]))