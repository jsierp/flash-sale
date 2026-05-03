from pydantic import BaseModel
from datetime import datetime


class Event(BaseModel):
    event_id: str
    name: str
    venue: str
    total_tickets: int
    available_tickets: int
    starts_at: datetime
    price: int
