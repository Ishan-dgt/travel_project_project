from fastapi import APIRouter
from backend.connectors.weather_api import get_weather

router = APIRouter(prefix="/weather")

@router.get("/")
def get_weather_route(city: str):
    return get_weather(city)
