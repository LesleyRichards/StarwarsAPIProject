import json

class JSONFileHandler:
    @staticmethod
    def save(data, filename):
        try:
            with open(filename, "w", encoding="utf-8") as f:
                json.dump(data, f, indent=4)
            print(f"Saved: {filename}")
            return True
        except Exception as e:
            print(f"Error saving {filename}: {e}")
            return False

    @staticmethod
    def load(filename):
        try:
            with open(filename, "r", encoding="utf-8") as f:
                return json.load(f)
        except Exception as e:
            print(f"Error reading {filename}: {e}")
            return None
