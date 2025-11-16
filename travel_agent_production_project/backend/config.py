import os
from dotenv import load_dotenv
load_dotenv()

API_KEYS = {
    "FLIGHTS": os.getenv("API_FLIGHTS_KEY"),
    "HOTELS": os.getenv("API_HOTELS_KEY"),
    "WEATHER": os.getenv("API_WEATHER_KEY"),
    "POI": os.getenv("API_POI_KEY"),
}
