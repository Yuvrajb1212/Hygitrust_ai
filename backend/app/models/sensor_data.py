from sqlalchemy import Column, Integer, String, Float, DateTime
from datetime import datetime

from backend.app.database.database import Base


class SensorData(Base):
    __tablename__ = "sensor_data"

    id = Column(Integer, primary_key=True, index=True)
    device_id = Column(String, nullable=False)
    temperature = Column(Float, nullable=False)
    humidity = Column(Float, nullable=False)
    gas_level = Column(Float, nullable=True)
    timestamp = Column(DateTime, default=datetime.utcnow)
