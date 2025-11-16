# Travel Planning Agent — Capstone Project

**Author:** Ishan Dasgupta

---

## Problem Statement
Modern trip planning requires users to search multiple platforms (flights, hotels, attractions, weather) and manually combine results to make decisions. This is time-consuming, error-prone, and difficult for travellers who have constraints (budget, duration, accessibility, preferences). The Travel Planning Agent solves this by aggregating search results from multiple APIs, applying simple ranking and business rules, and returning concise itineraries that match user requirements. This reduces planning time, helps users compare options side-by-side, and enables a more personalized travel experience.

Why this is important:
- Saves time by centralizing search across providers.
- Helps users make better trade-offs (price vs. duration vs. comfort).
- Enables quick iteration (e.g., “show cheaper options” or “filter for hotels near city center”).
- Useful for students, solo travellers, and small travel agencies who want a low-cost planning assistant.

---

## Why agents?
Agents are the right solution because they can **orchestrate multiple tools and APIs**, maintain conversational context, and execute multi-step workflows automatically:
- **Tool orchestration:** Agent coordinates flight, hotel, POI and weather connectors and merges results.
- **Context & memory:** Keeps short-term session memory (preferences, previous searches) so follow-up questions are meaningful.
- **Decision logic:** Agents can apply business rules and multi-criteria scoring to present ranked options.
- **Extensibility:** New tools (train search, car rentals, booking partners) can be added as additional skills to the agent without changing the UI.

An agent provides the glue between user intent and multiple specialized services and is therefore the natural architectural pattern for this problem.

---

## What you created — Overall architecture
High-level components:

1. **Frontend (Streamlit)**  
   - Simple UI for inputting origin, destination, dates, budget and viewing results.
   - Presents flights, hotels, POIs, and weather in readable cards.

2. **Backend (FastAPI)**  
   - Orchestrator / Travel Agent: receives requests, invokes connectors, aggregates and ranks results.
   - Routers/API endpoints for flights, hotels, weather, POI, and a single `/plan-trip` endpoint.

3. **Connectors (tool/agents)**  
   - `flights_api.py`, `hotels_api.py`, `weather_api.py`, `poi_api.py` — each abstracts an external provider (Amadeus/Tequila, Booking/RapidAPI, OpenWeather, Google Places).
   - Each connector returns normalized JSON so the orchestrator can combine them easily.

4. **Cache & Logging**  
   - Simple in-memory caching (TTLCache) to reduce API calls and speed responses during a session.
   - Central logging for observability.

5. **Config & Secrets**  
   - `.env` for API keys. Connectors detect missing keys and fall back to mock/sample responses for offline demos.

Diagram (simplified):
