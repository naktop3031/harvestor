from pydantic import BaseModel
from enum import Enum
from typing import List, Optional

class DivisionModel(BaseModel):
    name: str
    description: str
    list_id_users: Optional[List[str]] = []
    class Config:
        json_schema_extra = {
            "example": {
                "name": "Divize 1",
                "description": "Lorem ipsum dolor sit amet, consectetur adipiscing elit. Nulla euismod, nisl vitae aliquam ultricies, nunc nisl ultricies nunc, vitae ul",
                "list_id_users": ["4cd43d80-6881-4046-9931-6a7fc0b64301","4cd43d80-6881-4046-9931-6a7fc0b64302"],
            }
        }