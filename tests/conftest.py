import pytest
from fastapi.testclient import TestClient

import src.app as app_module


@pytest.fixture
def activity(monkeypatch):
    activity = {
        "description": "Test activity",
        "schedule": "Friday",
        "max_participants": 4,
        "participants": ["first+tag@example.org", "other@example.org"],
    }
    monkeypatch.setattr(app_module, "activities", {"Test Activity": activity})
    return activity


@pytest.fixture
def client(activity):
    with TestClient(app_module.app) as test_client:
        yield test_client
