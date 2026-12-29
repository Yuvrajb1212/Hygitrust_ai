from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from typing import List

from backend.app.database.database import get_db
from backend.app.models.hotel import Hotel
from backend.app.schemas.hotel import HotelCreate, HotelResponse


router = APIRouter(prefix="/hotels", tags=["Hotels"])


@router.post("/", response_model=HotelResponse, status_code=201)
def create_hotel(data: HotelCreate, db: Session = Depends(get_db)):
    hotel = Hotel(**data.model_dump())

    db.add(hotel)
    db.commit()
    db.refresh(hotel)

    return hotel


@router.get("/", response_model=List[HotelResponse])
def get_hotels(db: Session = Depends(get_db)):
    return db.query(Hotel).all()


@router.get("/{hotel_id}", response_model=HotelResponse)
def get_hotel(hotel_id: int, db: Session = Depends(get_db)):
    hotel = db.query(Hotel).filter(Hotel.id == hotel_id).first()

    if not hotel:
        raise HTTPException(status_code=404, detail="Hotel not found")

    return hotel