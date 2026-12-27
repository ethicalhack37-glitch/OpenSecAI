import unittest
from fastapi.testclient import TestClient

from opensecai.api import app


class TestAPI(unittest.TestCase):

    @classmethod
    def setUpClass(cls):
        cls.client = TestClient(app)

    def test_home_endpoint(self):
        response = self.client.get("/")

        self.assertEqual(response.status_code, 200)
        self.assertEqual(response.json(), {
            "project": "OpenSecAI",
            "version": "0.1.0",
            "status": "running",
            "message": "Welcome to OpenSecAI!",
        })

    def test_health_endpoint(self):
        response = self.client.get("/health")

        self.assertEqual(response.status_code, 200)
        self.assertEqual(response.json(), {
            "status": "healthy",
            "environment": "development",
        })


if __name__ == "__main__":
    unittest.main()

