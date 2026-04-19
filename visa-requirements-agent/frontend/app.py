import streamlit as st
import requests

API_URL = "http://127.0.0.1:8000/visa"

st.title("🌍 Visa AI Assistant")

passport = st.text_input("Enter Passport Country")
destination = st.text_input("Enter Destination Country")
purpose = st.selectbox("Purpose", ["tourist", "student", "work"])

if st.button("Get Visa Info"):
    res = requests.post(API_URL, json={
        "passport": passport,
        "destination": destination,
        "purpose": purpose
    })

    st.write(res.json()["result"])