from pydantic import BaseModel
from enum import Enum
from datetime import datetime
from typing import List, Optional

class ActivityState(str,Enum):
    not_started = "Připravená"
    in_progress = "V procesu"
    completed = "Dokončena"
    unset = ""

class WoodQuality(str,Enum):
    good = "Dobrá"
    medium = "Střední"
    bad = "Špatná"
    unset = ""

class Wood(BaseModel):
    type: Optional[str] = ""
    amount: Optional[int] = 0
    average_length: Optional[float] = 0.0
    quality: Optional[WoodQuality] = None

class ActivityModel(BaseModel):
    title: str
    text: Optional[str] = ""
    state: ActivityState
    user_id: str
    latitude: float
    longitude: float
    deviation: Optional[float] = 0.0
    time: datetime
    wood: Optional[Wood] = None
    subpage_link: Optional[str] = ""
    division_id: Optional[str] = ""

    class Config:
        arbitrary_types_allowed = True
        json_schema_extra = {
            "example": {
                "title": "Zvoz dreva",
                "text": "Lorem ipsum dolor sit amet, consectetur adipiscing elit. Nulla euismod, nisl vitae aliquam ultricies, nunc nisl ultricies nunc, vitae ul",
                "state": "Připravená",
                "user_id": "4cd43d80-6881-4046-9931-6a7fc0b64301",
                "latitude": 50.123456,
                "longitude": 14.123456,
                "deviation": 0.123456,
                "time": "2021-01-01 12:00:00",
                "wood": {
                    "type": "Borovice",
                    "amount": 10,
                    "average_length": 2.5,
                    "quality": "Dobrá"
                },
                "subpage_link": "https://www.google.com",
                "division_id": "4cd43d80-6881-4046-9931-6a7fc0b64301"
            }
        }
