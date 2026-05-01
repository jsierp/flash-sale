import pytest
from app import db


def test_get_client_raises_when_mongo_uri_missing(monkeypatch: pytest.MonkeyPatch) -> None:
    monkeypatch.delenv("MONGO_URI", raising=False)
    db.get_client.cache_clear()

    with pytest.raises(RuntimeError, match="MONGO_URI is not set!"):
        db.get_client()


def test_get_database_raises_when_dbname_missing(monkeypatch: pytest.MonkeyPatch) -> None:
    monkeypatch.setenv("MONGO_URI", "mongodb://root:password@mongo:27017/")
    monkeypatch.delenv("MONGO_DBNAME", raising=False)
    db.get_client.cache_clear()

    with pytest.raises(RuntimeError, match="MONGO_DBNAME is not set!"):
        db.get_database()