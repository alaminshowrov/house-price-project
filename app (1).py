
import pandas as pd
import joblib
import streamlit as st

st.title("🏠 House Price Prediction (Bangladesh)")

model = joblib.load("house_price_model.pkl")

st.header("Enter House Details")

bed = st.number_input("Bedrooms", 1, 10, 3)
bath = st.number_input("Bathrooms", 1, 10, 2)
living = st.number_input("Living area", 300, 10000, 1500)
lot = st.number_input("Lot area", 500, 20000, 3000)
floors = st.number_input("Floors", 1, 3, 1)
condn = st.number_input("Condition (1–5)", 1, 5, 3)
grade = st.number_input("Grade (1–13)", 1, 13, 7)
year = st.number_input("Built Year", 1900, 2025, 2005)
schools = st.number_input("Nearby schools", 0, 10, 3)
airport = st.number_input("Distance from airport (km)", 0, 60, 15)

if st.button("Predict Price"):
    data = [[bed, bath, living, lot, floors, condn, grade, year, schools, airport]]
    pred = model.predict(data)[0]
    st.success(f"💰 Estimated Price: {round(pred, 2)}")
