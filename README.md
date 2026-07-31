# Star Wars SWAPI & PyMongo Integration

A Python project that fetches Star Wars dataset collections (people and starships) from the **SWAPI** (Star Wars API) service, caches them locally as JSON files, and maps relationships (such as pilot URLs to character records) stored within a **MongoDB** database.

---

## Project Structure

```text
StarwarsAPIProject/
├── src/
│   ├── json_file_handler.py        # Generic file handler for reading and writing JSON data
│   ├── main.py                     # Entry point orchestrating API fetching, processing, and DB queries
│   ├── star_wars_api.py            # API client for fetching Star Wars resources (SWAPI)
│   ├── star_wars_data_processor.py # Business logic to sync API data and map pilot URLs to Mongo ObjectIDs
│   └── star_wars_repository.py     # MongoDB interface using PyMongo (fetches maps, upserts starships)
├── test/
│   └── starwars_test.py            # Unit test suite with mocks (unittest)
├── .env                            # Environment variables (ignored by Git)
├── .env.example                    # Sample environment configuration file
├── .gitignore                      # Git ignore rules (.env, __pycache__, etc.)
├── people.json                     # Cached SWAPI people collection (generated)
├── starships.json                  # Cached SWAPI starships collection (generated)
└── README.md                       # Project documentation
```

---

## Getting Started

### Prerequisites

* **Python 3.8+** installed
* **MongoDB** running locally (`mongodb://localhost:27017/`) or access to a MongoDB Atlas cluster.
* A MongoDB database named `starwars` containing a `characters` collection populated with Star Wars characters.

---

### Installation & Setup

1. **Clone the repository:**
   ```powershell
   git clone https://github.com/LesleyRichards/StarwarsAPIProject.git
   cd StarwarsAPIProject
   ```

2. **Install required dependencies:**
   ```powershell
   pip install -r requirements.txt
   ```

3. **Configure Environment Variables:**
   Create a `.env` file in the project root directory (or copy `.env.example`):
   ```powershell
   # In PowerShell
   Copy-Item .env.example .env
   ```

   Ensure your `.env` contains:
   ```env
   MONGO_URI=mongodb://localhost:27017/
   MONGO_DB_NAME=starwars
   SWAPI_BASE_URL=https://swapi.info/api
   ```

---

## How to Run

### Run the Main Pipeline
Execute `main.py` to sync local JSON caches, parse relationships, upsert starship pilot mapping into MongoDB, and view final aggregated output:

```powershell
python src/main.py
```

### Run Unit Tests
To run the full suite of unit tests with zero side effects (using `unittest` and `unittest.mock`):

```powershell
python -m unittest discover -s test -p "*_test.py"
```

## Tech Stack

* **Language:** Python
* **Database:** MongoDB (via PyMongo)
* **HTTP Client:** Requests
* **API:** [SWAPI (Star Wars API)](https://swapi.info/)
