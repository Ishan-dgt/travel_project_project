from backend.connectors.flights_api import search_flights
from backend.connectors.hotels_api import search_hotels
from backend.connectors.weather_api import get_weather
from backend.connectors.poi_api import get_poi
from backend.cache import cache_get, cache_set

class TravelAgent:

    def generate_itinerary(self, payload):
        origin = payload.get("origin")
        destination = payload.get("destination")
        date = payload.get("date")

        key = f"{origin}-{destination}-{date}"
        cached = cache_get(key)
        if cached:
            return cached

        data = {
            "flights": search_flights(origin, destination, date),
            "hotels": search_hotels(destination),
            "weather": get_weather(destination),
            "places_to_visit": get_poi(destination)
        }

        cache_set(key, data)
        return data
