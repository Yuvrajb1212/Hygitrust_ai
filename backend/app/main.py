from fastapi import FastAPI

from backend.app.api import sensors, hotels
from backend.app.models.sensor_data import SensorData
from backend.app.models.hotel import Hotel
from backend.app.database.database import engine, Base

Base.metadata.create_all(bind=engine)

app = FastAPI(title="HygiTrust AI API", version="1.0.0")

app.include_router(sensors.router)
app.include_router(hotels.router)


@app.get("/")
def read_root():
    return {
        "message": "Welcome to HygiTrust AI API",
        "status": "active"
    }