from functools import lru_cache
from pymongo import MongoClient
from pymongo.database import Database
from pymongo.collection import Collection
import os


@lru_cache
def get_client() -> MongoClient:
    uri = os.environ.get("MONGO_URI")
    if uri is None:
        raise RuntimeError("MONGO_URI is not set!")
    return MongoClient(uri)


def get_database() -> Database:
    client = get_client()
    dbname = os.environ.get("MONGO_DBNAME")
    if dbname is None:
        raise RuntimeError("MONGO_DBNAME is not set!")
    return client.get_database(dbname)


def get_events_collection() -> Collection:
    return get_database().get_collection("events")
