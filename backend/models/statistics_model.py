from pydantic import BaseModel
from enum import Enum
from typing import List, Optional

class GeoModel(BaseModel):
    harvested_trees: int
    number_of_worked_hours: float
    keycloak_id: str
    class Config:
        json_schema_extra = {
            "example": {
                "keycloak_id": "12345678-1234-1234-1234-123456789012",
                "harvested_trees": 123,
                "number_of_worked_hours": 12.3456
            }
        }