import json

def get_json_dict(json_file_name):
    with open(json_file_name, 'r') as f:
        data = json.load(f)
        return data

starships = get_json_dict("starships.json")
people = get_json_dict("people.json")

# print(type(get_json_dict("starships.json")[0]))

def parse_url(url):
    collection, id = url.split("/")[-2:]
    return collection, id

def get_item(collection, id):
    if collection == "people":
        return people[int(id) - 1]
    elif collection == "starships":
        return starships[int(id) - 1]
    return None

for i in starships:
    if i["pilots"]:
        # print(i["name"], i["pilots"])
        print(f"Ship Name: {i["name"]}")
        for j in i["pilots"]:
            print(get_item(*parse_url(j))["name"])



# function_to_do_thing()