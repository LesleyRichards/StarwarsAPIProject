import os
import requests
from dotenv import load_dotenv

load_dotenv()

class StarWarsAPIClient:
    def __init__(self, base_url=None, timeout=10):
        self.base_url = base_url or os.getenv("SWAPI_BASE_URL", "https://swapi.info/api")
        self.timeout = timeout
        self.session = requests.Session()

    def fetch_resource(self, resource_name):
        url = f"{self.base_url}/{resource_name}"
        try:
            response = self.session.get(url, timeout=self.timeout)
            response.raise_for_status()
            data = response.json()
            if isinstance(data, dict):
                return data.get("results", data)
            return data
        except Exception as e:
            print(f"Error fetching {resource_name}: {e}")
            return None
