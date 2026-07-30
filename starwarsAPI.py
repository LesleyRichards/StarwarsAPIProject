import json
import requests

def starships_fetch_and_save_swapi_data(req_col):
    filename = f"{req_col}.json"
    url = f"https://swapi.info/api/{req_col}"
    try:
        response = requests.get(url)
        response.raise_for_status()
        data = response.json()
        print(data)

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

req_col_list = ["starships", "people"]


for col in req_col_list:
    starships_fetch_and_save_swapi_data(col)