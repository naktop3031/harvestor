from pydantic import BaseModel

class PhotoData(BaseModel):
    volume: int
    length: int
    type: str
    timestamp: str
    lat: float
    long: float
    accuracy: float