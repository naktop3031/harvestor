from pydantic import BaseModel
from enum import Enum
from typing import List, Optional


class UserModel(BaseModel):
    first_name: str
    last_name: str
    mail: str
    class Config:
        json_schema_extra = {
            "example": {
                "first_name": "John",
                "last_name": "Doe",
                "mail": "john.doe@example.com",
            }
        }