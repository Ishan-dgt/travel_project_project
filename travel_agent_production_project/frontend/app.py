import streamlit as st
import requests

st.title("Travel Planning Agent")
st.image("banner.png")

origin = st.text_input("From:")
destination = st.text_input("To:")
date = st.date_input("Travel Date")

if st.button("Plan Trip"):
    payload = {
        "origin": origin,
        "destination": destination,
        "date": str(date)
    }
    response = requests.post("http://127.0.0.1:8000/plan-trip", json=payload)
    st.json(response.json())
