from fastapi import APIRouter
from backend.connectors.hotels_api import search_hotels

router = APIRouter(prefix="/hotels")

@router.get("/")
def get_hotels(city: str):
    return search_hotels(city)
