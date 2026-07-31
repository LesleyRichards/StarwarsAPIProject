import json
from src.star_wars_api import StarWarsAPIClient
from src.star_wars_repository import StarWarsRepository
from src.star_wars_data_processor import StarWarsDataProcessor

if __name__ == "__main__":
    api = StarWarsAPIClient()
    repo = StarWarsRepository()
    processor = StarWarsDataProcessor(api_client=api, db_repo=repo)

    # 1. Fetch & save JSON files locally
    processor.sync_data(["starships", "people"])

    # 2. Match IDs & save to MongoDB
    processor.process_starships()

    # 3. Print output results
    results = repo.get_starships_with_pilots()
    print(json.dumps(results, indent=2, default=str))

    repo.close()
