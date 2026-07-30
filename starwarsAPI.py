import requests

class APIRequests:
    def __init__(self, api_key):

        self.api_key = api_key

        def fetch_swapi_data():
            url = f"https://swapi.info/api/starships"
            try:
                response = requests.get(url)
                response.raise_for_status()
                data = response.json()
                print(data)
                return data
            except requests.exceptions.RequestException as e:
                print(f"Error fetching data: {e}")
                return None

        fetch_swapi_data()

