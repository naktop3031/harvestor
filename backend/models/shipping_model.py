from pydantic import BaseModel
from enum import Enum
from datetime import datetime
from typing import List, Optional

class ShippingState(str,Enum):
    not_started = "Připravený"
    in_progress = "V procesu"
    completed = "Dokončeny"
    unset = ""

class ShippingModel(BaseModel):
    title: str
    text: Optional[str] = ""
    state: ShippingState
    latitude_start: float
    longitude_start: float
    latitude_end: float
    longitude_end: float
    time: datetime
    activity_id: Optional[str] = ""

    class Config:
        arbitrary_types_allowed = True
        json_schema_extra = {
            "example": {
                "title": "Zvoz dreva",
                "text": "Lorem ipsum dolor sit amet, consectetur adipiscing elit. Nulla euismod, nisl vitae aliquam ultricies, nunc nisl ultricies nunc, vitae ul",
                "state": "Připravená",
                "latitude_start": 50.123456,
                "longitude_start": 14.123456,
                "latitude_end": 50.123456,
                "longitude_end": 14.123456,
                "time": "2021-01-01 12:00:00",
                "activity_id": "4cd43d80-6881-4046-9931-6a7fc0b64301"
            }
        }
