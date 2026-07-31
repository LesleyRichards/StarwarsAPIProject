import json
import pymongo


def get_json_dict(json_file_name):
    with open(json_file_name, 'r') as f:
        data = json.load(f)
        return data

starships = get_json_dict("starships.json")
people = get_json_dict("people.json")

client = pymongo.MongoClient()
db = client["starwars"]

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
    pilots = []

    for j in i["pilots"]:
        name = get_item(*parse_url(j))["name"]

        character = db.characters.find_one({"name": name})

        if character:
            pilots.append(character["_id"])
        else:
            print(f"Pilot not found: {name}")

    starship = i.copy()
    starship["pilots"] = pilots

    db.starships.update_one(
        {"name": i["name"]},
        {"$set": starship},
        upsert=True
    )

print("Starships:", db.starships.count_documents({}))

client.close()

#             db
#             object_id = db.characters.find_one({"name": name})["_id"]
#             # print(f"Object ID: {object_id}")
#             pilots.append(object_id)
#         print(f"Pilots: {pilots}")
#
#
# luke = db.characters.find({"name" : "Luke Skywalker"})
# print(luke)
# # function_to_do_thing()

client.close()