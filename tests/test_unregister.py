import unittest
from unittest.mock import patch

from fastapi.testclient import TestClient

from src.app import activities, app


class UnregisterTests(unittest.TestCase):
    def setUp(self):
        self.activity = {
            "description": "Test",
            "schedule": "Friday",
            "max_participants": 4,
            "participants": ["first+tag@example.org", "other@example.org"],
        }
        self.activities_patch = patch.dict(activities, {"Test Activity": self.activity})
        self.activities_patch.start()
        self.addCleanup(self.activities_patch.stop)
        self.client = TestClient(app)
        self.addCleanup(self.client.close)

    def test_unregister_removes_only_selected_participant(self):
        response = self.client.delete(
            "/activities/Test%20Activity/signup",
            params={"email": "first+tag@example.org"},
        )

        self.assertEqual(response.status_code, 200)
        self.assertEqual(self.activity["participants"], ["other@example.org"])
        self.assertEqual(
            self.client.get("/activities").json()["Test Activity"]["participants"],
            ["other@example.org"],
        )

    def test_unknown_activity_or_participant_returns_not_found(self):
        missing_activity = self.client.delete(
            "/activities/Unknown/signup", params={"email": "first+tag@example.org"}
        )
        missing_participant = self.client.delete(
            "/activities/Test%20Activity/signup", params={"email": "missing@example.org"}
        )

        self.assertEqual(missing_activity.status_code, 404)
        self.assertEqual(missing_participant.status_code, 404)
        self.assertEqual(
            self.activity["participants"], ["first+tag@example.org", "other@example.org"]
        )
