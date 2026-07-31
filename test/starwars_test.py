import unittest
from unittest.mock import patch, mock_open, MagicMock

from src.json_file_handler import JSONFileHandler
from src.star_wars_api import StarWarsAPIClient
from src.star_wars_data_processor import StarWarsDataProcessor
from src.star_wars_repository import StarWarsRepository


class TestJSONFileHandler(unittest.TestCase):
    """Unit tests for JSONFileHandler"""

    @patch("builtins.print")
    @patch("builtins.open", new_callable=mock_open)
    @patch("json.dump")
    def test_save_success(self, mock_json_dump, mock_file, mock_print):
        data = [{"name": "X-wing"}]
        result = JSONFileHandler.save(data, "test.json")
        self.assertTrue(result)

    @patch("builtins.print")
    @patch("builtins.open", side_effect=IOError("Permission denied"))
    def test_save_failure(self, mock_file, mock_print):
        result = JSONFileHandler.save({}, "test.json")
        self.assertFalse(result)

    @patch("builtins.print")
    @patch("builtins.open", new_callable=mock_open, read_data='[{"name": "Luke"}]')
    def test_load_success(self, mock_file, mock_print):
        data = JSONFileHandler.load("test.json")
        self.assertEqual(data, [{"name": "Luke"}])

    @patch("builtins.print")
    @patch("builtins.open", side_effect=FileNotFoundError("File not found"))
    def test_load_failure(self, mock_file, mock_print):
        data = JSONFileHandler.load("missing.json")
        self.assertIsNone(data)


class TestStarWarsAPIClient(unittest.TestCase):
    """Unit tests for StarWarsAPIClient"""

    @patch("builtins.print")
    @patch.object(StarWarsAPIClient, "__init__", lambda self: None)
    @patch("requests.Session.get")
    def test_fetch_resource_success(self, mock_get, mock_print):
        mock_response = MagicMock()
        mock_response.raise_for_status.return_value = None
        mock_response.json.return_value = [{"name": "Millennium Falcon"}]

        client = StarWarsAPIClient()
        client.base_url = "https://swapi.info/api"
        client.timeout = 10
        client.session = MagicMock()
        client.session.get.return_value = mock_response

        data = client.fetch_resource("starships")
        self.assertEqual(data, [{"name": "Millennium Falcon"}])

    @patch("builtins.print")
    @patch.object(StarWarsAPIClient, "__init__", lambda self: None)
    def test_fetch_resource_error(self, mock_print):
        client = StarWarsAPIClient()
        client.base_url = "https://swapi.info/api"
        client.timeout = 10
        client.session = MagicMock()
        client.session.get.side_effect = Exception("Network Error")

        data = client.fetch_resource("starships")
        self.assertIsNone(data)


class TestStarWarsDataProcessor(unittest.TestCase):
    """Unit tests for StarWarsDataProcessor"""

    def setUp(self):
        self.mock_api = MagicMock()
        self.mock_repo = MagicMock()
        self.processor = StarWarsDataProcessor(self.mock_api, self.mock_repo)

    @patch.object(JSONFileHandler, "save")
    def test_sync_data(self, mock_save):
        self.mock_api.fetch_resource.return_value = [{"name": "Luke Skywalker"}]
        self.processor.sync_data(["people"])
        self.mock_api.fetch_resource.assert_called_once_with("people")

    @patch("builtins.print")
    @patch.object(JSONFileHandler, "load")
    def test_process_starships(self, mock_load, mock_print):
        mock_load.side_effect = [
            [{"name": "X-wing", "pilots": ["https://swapi.info/api/people/1/"]}],
            [{"name": "Luke Skywalker", "url": "https://swapi.info/api/people/1/"}]
        ]
        self.mock_repo.fetch_character_name_to_id_map.return_value = {
            "Luke Skywalker": "mock_obj_id_123"
        }

        self.processor.process_starships()
        self.mock_repo.upsert_starship.assert_called_once_with("X-wing", ["mock_obj_id_123"])


class TestStarWarsRepository(unittest.TestCase):
    """Unit tests for StarWarsRepository using mocks"""

    @patch("pymongo.MongoClient")
    def test_fetch_character_name_to_id_map(self, mock_client_cls):
        mock_client = MagicMock()
        mock_db = MagicMock()
        mock_collection = MagicMock()

        mock_client_cls.return_value = mock_client
        mock_client.__getitem__.return_value = mock_db
        mock_db.characters = mock_collection

        mock_collection.find.return_value = [
            {"_id": "id1", "name": "Luke Skywalker"}
        ]

        repo = StarWarsRepository()
        mapping = repo.fetch_character_name_to_id_map()
        self.assertEqual(mapping, {"Luke Skywalker": "id1"})

    @patch("pymongo.MongoClient")
    def test_upsert_starship(self, mock_client_cls):
        mock_client = MagicMock()
        mock_db = MagicMock()
        mock_collection = MagicMock()

        mock_client_cls.return_value = mock_client
        mock_client.__getitem__.return_value = mock_db
        mock_db.starships = mock_collection

        repo = StarWarsRepository()
        repo.upsert_starship("X-wing", ["id1"])

        mock_collection.update_one.assert_called_once_with(
            {"name": "X-wing"},
            {"$set": {"name": "X-wing", "pilots": ["id1"]}},
            upsert=True
        )


if __name__ == "__main__":
    unittest.main()