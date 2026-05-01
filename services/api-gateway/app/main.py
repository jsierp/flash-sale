from fastapi import FastAPI
from .db import get_events_collection
from .schemas import Event

app = FastAPI()


@app.get("/")
def root() -> dict[str, str]:
    return {"message": "Welcome to Flash Sale ® 2026"}


@app.get("/events")
def events() -> list[Event]:
    events = get_events_collection()
    events_data = events.find({}, {"_id": 0}).sort("starts_at", 1)
    return [Event.model_validate(event) for event in events_data]
