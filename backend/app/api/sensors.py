from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from typing import List

from backend.app.database.database import get_db
from backend.app.models.sensor_data import SensorData
from backend.app.schemas.sensor_data import SensorDataCreate, SensorDataResponse

router = APIRouter(prefix="/sensors", tags=["Sensors"])

@router.post("/", response_model=SensorDataResponse)
def create_sensor_reading(data: SensorDataCreate, db: Session = Depends(get_db)):
    db_item = SensorData(
        device_id=data.device_id,
        temperature=data.temperature,
        humidity=data.humidity,
        gas_level=data.gas_level
    )
    db.add(db_item)
    db.commit()
    db.refresh(db_item)
    return db_item

@router.get("/", response_model=List[SensorDataResponse])
def get_sensor_readings(skip: int = 0, limit: int = 100, db: Session = Depends(get_db)):
    readings = db.query(SensorData).offset(skip).limit(limit).all()
    return readings
