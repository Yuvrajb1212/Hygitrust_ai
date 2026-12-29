from pydantic import BaseModel, ConfigDict
from typing import Optional
from datetime import datetime


class HotelCreate(BaseModel):
    name: str
    address: str
    city: str
    contact_person: Optional[str] = None
    phone: str
    email: Optional[str] = None


class HotelResponse(HotelCreate):
    id: int
    is_active: bool
    created_at: datetime

    model_config = ConfigDict(from_attributes=True)