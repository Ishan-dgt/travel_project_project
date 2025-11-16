✈️ Travel Planning Multi-Agent System
AI-Powered Trip Planner using FastAPI, Streamlit, and Real APIs
<p align="center"> <img src="https://img.shields.io/badge/Framework-FastAPI-009485?style=for-the-badge&logo=fastapi"> <img src="https://img.shields.io/badge/UI-Streamlit-ff4b4b?style=for-the-badge&logo=streamlit"> <img src="https://img.shields.io/badge/Language-Python-3670A0?style=for-the-badge&logo=python"> <img src="https://img.shields.io/badge/AI-Agents-blueviolet?style=for-the-badge&logo=ai"> </p>
📑 Table of Contents

📌 Problem Statement

🤖 Why Agents?

🏗️ Project Architecture

🧠 Multi-Agent System

🎥 Demo

🛠️ Tech Stack

📊 UML Diagrams

🔮 Future Improvements

📌 Problem Statement

Planning a trip requires switching between multiple platforms — flights, hotels, weather, POIs — making the process slow and confusing.

Goal: Build a unified AI agent system that automates the entire travel planning workflow.

🤖 Why Agents?

AI Agents are perfect because they:

Autonomously perform tasks

Collaborate with each other (multi-agent workflow)

Integrate APIs

Reduce manual work

Provide accurate, personalized travel plans

This system uses 4 cooperating agents:

✈️ Flight Agent

🏨 Hotel Agent

☁️ Weather Agent

📍 POI (Places) Agent

🏗️ Project Architecture
┌──────────────────────────────┐
│          Streamlit UI        │
└───────────────┬──────────────┘
                │ API Calls  
┌───────────────▼──────────────┐
│          FastAPI Backend     │
└───────┬─────────┬────────────┘
        │         │
┌───────▼───┐ ┌───▼────────────┐
│   Agents   │ │ External APIs  │
└────────────┘ └────────────────┘

🧠 Multi-Agent System
Agent	Responsibility
✈️ Flight Agent	Search flights, prices, routes
🏨 Hotel Agent	Get hotel availability + pricing
☁️ Weather Agent	Fetch real-time weather info
📌 POI Agent	Popular places, attractions

Each agent provides structured data → compiled into a final travel plan.

🎥 Demo

Add screenshots or GIF here (Streamlit UI).

🛠️ Tech Stack
Layer	Technology
Backend	FastAPI
Frontend	Streamlit
Agents	Python multi-agent architecture
Data	API integrations (Flight, Hotel, Weather, POI)
Storage	Local cache
Logging	Python Logging
Docs	UML Diagrams
📊 UML Diagrams

All diagrams are generated and included below.

📁 Flight Booking System
🟦 Use Case Diagram

🟩 Activity Diagram

🟨 Component Diagram

🟧 Sequence Diagram

🔮 Future Improvements

If I had more time, I would:

Integrate real flight booking (Amadeus / Skyscanner API)

Add itinerary export (PDF, email)

Build a chatbot-style interface

Add travel budget optimization

Add currency conversion + maps integration
