import os
import pymongo
from dotenv import load_dotenv #Shoutout Declan

load_dotenv()

class StarWarsRepository:
    def __init__(self, connection_uri=None, db_name=None):
        uri = connection_uri or os.getenv("MONGO_URI", "mongodb://localhost:27017/")
        name = db_name or os.getenv("MONGO_DB_NAME", "starwars")
        self.client = pymongo.MongoClient(uri)
        self.db = self.client[name]

    def fetch_character_name_to_id_map(self):
        characters = self.db.characters.find({}, {"_id": 1, "name": 1})
        mapping = {}
        for char in characters:
            if "name" in char:
                mapping[char["name"]] = char["_id"]
        return mapping

    def upsert_starship(self, name, pilot_ids):
        self.db.starships.update_one(
            {"name": name},
            {"$set": {"name": name, "pilots": pilot_ids}},
            upsert=True
        )

    def get_starships_with_pilots(self):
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
        return list(self.db.starships.aggregate(pipeline))

    def close(self):
        self.client.close()
