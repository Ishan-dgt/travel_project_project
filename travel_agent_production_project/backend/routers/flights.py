from fastapi import APIRouter
from backend.connectors.flights_api import search_flights

router = APIRouter(prefix="/flights")

@router.get("/")
def get_flights(origin: str, dest: str, date: str):
    return search_flights(origin, dest, date)
