from fastapi import APIRouter
from backend.connectors.poi_api import get_poi

router = APIRouter(prefix="/poi")

@router.get("/")
def get_poi_route(city: str):
    return get_poi(city)
