from json_file_handler import JSONFileHandler

class StarWarsDataProcessor:
    def __init__(self, api_client, db_repo):
        self.api_client = api_client
        self.db_repo = db_repo
        self.file_handler = JSONFileHandler()

    def sync_data(self, collections):
        for col in collections:
            data = self.api_client.fetch_resource(col)
            if data:
                self.file_handler.save(data, f"{col}.json")

    def process_starships(self):
        starships = self.file_handler.load("starships.json")
        people = self.file_handler.load("people.json")

        if not starships or not people:
            print("Missing JSON files! Run sync_data first.")
            return

        url_to_name_map = {}
        for person in people:
            if "url" in person and "name" in person:
                url_to_name_map[person["url"]] = person["name"]

        name_to_id_map = self.db_repo.fetch_character_name_to_id_map()

        for starship in starships:
            pilot_ids = []
            for pilot_url in starship.get("pilots", []):
                pilot_name = url_to_name_map.get(pilot_url)
                if pilot_name and pilot_name in name_to_id_map:
                    pilot_ids.append(name_to_id_map[pilot_name])

            self.db_repo.upsert_starship(starship["name"], pilot_ids)
            print(f"Updated '{starship['name']}' with {len(pilot_ids)} pilots.")
