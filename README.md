# Star Wars SWAPI & PyMongo Integration

A Python project that fetches Star Wars dataset collections (people and starships) from the **SWAPI** (Star Wars API) service, caches them locally as JSON files, and maps relationships (such as pilot URLs to character records) stored within a **MongoDB** database.

---

## Project Structure

```text
StarwarsAPIProject/
├── .env                  # Environment variables (ignored by Git)
├── .env.example          # Sample environment configuration file
├── .gitignore            # Git ignore rules (.env, __pycache__, etc.)
├── fetch_data.py         # Fetches SWAPI data and saves JSON files locally
├── process_data.py       # Parses JSON files & matches pilots with MongoDB ObjectIDs
├── people.json           # Cached SWAPI people collection (generated)
├── starships.json        # Cached SWAPI starships collection (generated)
└── README.md             # Project documentation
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
   pip install requests pymongo python-dotenv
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

### Step 1: Fetch SWAPI Data
Run `fetch_data.py` to pull the latest `starships` and `people` endpoints from the API and save them as local JSON files:

```powershell
python fetch_data.py
```

### Step 2: Process & Map Relationships in MongoDB
Run `process_data.py` to read the cached JSON files, resolve pilot API links to character names, and retrieve their corresponding MongoDB `_id`s from the `starwars.characters` collection:

```powershell
python process_data.py
```

## Tech Stack

* **Language:** Python
* **Database:** MongoDB (via PyMongo)
* **HTTP Client:** Requests
* **API:** [SWAPI (Star Wars API)](https://swapi.info/)
