from fastapi import FastAPI, HTTPException
from .db import get_events_collection
from .schemas import Event

app = FastAPI()


@app.get("/")
def root() -> dict[str, str]:
    return {"message": "Welcome to Flash Sale ® 2026"}


@app.get("/events")
def get_events() -> list[Event]:
    events = get_events_collection()
    events_data = events.find({}, {"_id": 0}).sort("starts_at", 1)
    return [Event.model_validate(event) for event in events_data]


@app.get("/events/{event_id}")
def get_event(event_id: str) -> Event:
    events = get_events_collection()
    event_data = events.find_one({"event_id": event_id}, {"_id": 0})
    if event_data is None:
        raise HTTPException(status_code=404, detail="Event not found")
    return Event.model_validate(event_data)
