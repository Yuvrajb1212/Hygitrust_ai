from sqlalchemy import Column, Integer, Float, DateTime, String
from datetime import datetime
from backend.app.database.database import Base

class SensorData(Base):
    _tablename_ = "sensor_data"

    id = Column(Integer, primary_key=True, index=True)
    device_id = Column(String, index=True)
    temperature = Column(Float)
    humidity = Column(Float)
    gas_level = Column(Float, nullable=True)
    timestamp = Column(DateTime, default=datetime.utcnow)
