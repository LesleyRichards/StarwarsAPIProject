import json
import requests


def fetch_and_save_swapi_data(filename="starships.json"):
    url = "https://swapi.info/api/starships"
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


# Execute the function
fetch_and_save_swapi_data()