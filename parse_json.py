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

    starship = {
        "name": i["name"],
        "pilots": pilots
    }

    db.starships.update_one(
        {"name": i["name"]},
        {"$set": starship},
        upsert=True
    )

pipeline = [
    {
        "$lookup": {
            "from": "characters",
            "localField": "pilots",
            "foreignField": "_id",
            "as": "pilot_details"
        }
    },
    {
        "$project": {
            "_id": 0,
            "starship": "$name",
            "pilots": "$pilot_details.name"
        }
    }
]

results = db.starships.aggregate(pipeline)

for result in results:
    print(result)

client.close()