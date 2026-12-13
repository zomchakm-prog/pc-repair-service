import unittest

from src.app import app
from src.database import get_connection


class ApiTests(unittest.TestCase):

    def setUp(self):
        self.client = app.test_client()

    def test_create_repair_request(self):
        response = self.client.post(
            "/repair-requests",
            json={
                "customer_id": 1,
                "computer_id": 1,
                "description": "Не вмикається комп'ютер"
            }
        )

        self.assertEqual(response.status_code, 201)

        request_id = response.get_json()["id"]

        with get_connection() as connection:
            saved_request = connection.execute(
                "SELECT * FROM repair_requests WHERE id = ?",
                (request_id,)
            ).fetchone()

            self.assertIsNotNone(saved_request)
            self.assertEqual(saved_request["status"], "Created")

            connection.execute(
                "DELETE FROM repair_requests WHERE id = ?",
                (request_id,)
            )

    def test_missing_description_is_rejected(self):
        with get_connection() as connection:
            before = connection.execute(
                "SELECT COUNT(*) FROM repair_requests"
            ).fetchone()[0]

        response = self.client.post(
            "/repair-requests",
            json={
                "customer_id": 1,
                "computer_id": 1,
                "description": ""
            }
        )

        self.assertEqual(response.status_code, 400)

        with get_connection() as connection:
            after = connection.execute(
                "SELECT COUNT(*) FROM repair_requests"
            ).fetchone()[0]

        self.assertEqual(before, after)


if __name__ == "__main__":
    unittest.main()
    