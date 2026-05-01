from datetime import UTC, datetime

import pytest
from fastapi.testclient import TestClient

from app import db
from app.main import app


class FakeCursor:
    def __init__(self, docs: list[dict]) -> None:
        self.docs = docs

    def sort(self, field: str, direction: int) -> list[dict]:
        reverse = direction == -1
        return sorted(self.docs, key=lambda item: item[field], reverse=reverse)


class FakeCollection:
    def __init__(self, docs: list[dict]) -> None:
        self.docs = docs

    def find(self, *_args, **_kwargs) -> FakeCursor:
        return FakeCursor(self.docs)


def test_root_route_is_registered() -> None:
    paths = {route.path for route in app.routes}

    assert "/" in paths


def test_events_returns_list(monkeypatch: pytest.MonkeyPatch) -> None:
    fake_docs = [
        {
            "event_id": "event-2",
            "name": "Midnight Drop Show",
            "venue": "Arena B",
            "total_tickets": 50,
            "available_tickets": 50,
            "starts_at": datetime(2026, 6, 10, 20, 0, tzinfo=UTC),
            "price": 12000,
        },
        {
            "event_id": "event-1",
            "name": "Flash Arena Finals",
            "venue": "Arena A",
            "total_tickets": 100,
            "available_tickets": 100,
            "starts_at": datetime(2026, 6, 1, 18, 0, tzinfo=UTC),
            "price": 7500,
        },
    ]

    monkeypatch.setattr("app.main.get_events_collection", lambda: FakeCollection(fake_docs))

    client = TestClient(app)
    response = client.get("/events")

    assert response.status_code == 200
    assert response.json() == [
        {
            "event_id": "event-1",
            "name": "Flash Arena Finals",
            "venue": "Arena A",
            "total_tickets": 100,
            "available_tickets": 100,
            "starts_at": "2026-06-01T18:00:00Z",
            "price": 7500,
        },
        {
            "event_id": "event-2",
            "name": "Midnight Drop Show",
            "venue": "Arena B",
            "total_tickets": 50,
            "available_tickets": 50,
            "starts_at": "2026-06-10T20:00:00Z",
            "price": 12000,
        },
    ]


def test_events_returns_empty_list(monkeypatch: pytest.MonkeyPatch) -> None:
    monkeypatch.setattr("app.main.get_events_collection", lambda: FakeCollection([]))

    client = TestClient(app)
    response = client.get("/events")

    assert response.status_code == 200
    assert response.json() == []
