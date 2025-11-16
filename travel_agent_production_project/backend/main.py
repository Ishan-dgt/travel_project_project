from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
import uvicorn

from backend.routers import flights, hotels, weather, poi
from backend.agent import TravelAgent

app = FastAPI(title="Travel Planning Agent API")

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_methods=["*"],
    allow_headers=["*"]
)

# Routers
app.include_router(flights.router)
app.include_router(hotels.router)
app.include_router(weather.router)
app.include_router(poi.router)

agent = TravelAgent()

@app.get("/")
def home():
    return {"message": "Travel Planning Agent API is running"}

@app.post("/plan-trip")
def plan_trip(payload: dict):
    return agent.generate_itinerary(payload)

if __name__ == "__main__":
    uvicorn.run("backend.main:app", reload=True)
