import json
import requests
import pymongo


class StarWarsAPI:
    def __init__(self):
        self.starships = None
        self.people = None

    def starships_fetch_and_save_swapi_data(self, req_col):
        filename = f"{req_col}.json"
        url = f"https://swapi.info/api/{req_col}"

        try:
            response = requests.get(url)
            response.raise_for_status()
            data = response.json()

            with open(filename, "w", encoding="utf-8") as f:
                json.dump(data, f, indent=4)

            print(f"Data successfully saved to {filename}")
            return data

        except requests.exceptions.RequestException as e:
            print(f"Error fetching data: {e}")
            return None
        except IOError as e:
            print(f"Error saving file: {e}")
            return None

    def load_json(self, json_file_name):
        with open(json_file_name, 'r') as f:
            data = json.load(f)
            return data

    def starwars_parse_url(self, url):
        collection, id = url.split("/")[-2:]
        return collection, id

    def get_item(self, collection, id):
        if collection == "people":
            return self.people[int(id) - 1]
        elif collection == "starships":
            return self.starships[int(id) - 1]
        return None

class StarWarsMongoClient:
    def __init__(self):
        self.client =  pymongo.MongoClient()
        self.db = self.client["starwars"]

    def get_character_id(self, name):
        character = self.db.characters.find_one({"name": name})
        if character:
            return character["_id"]
        else:
            print(f"Pilot not found: {name}")
        return None

    def starship_upsert(self, name, pilots):
        self.db.starships.update_one(
            {"name": name},
            {"$set": {"name": name, "pilots": pilots}},
            upsert=True
        )

    def pipeline(self):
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

        results = self.db.starships.aggregate(pipeline)

    def close(self):
        self.client.close()

# req_col_list = ["starships", "people"]

