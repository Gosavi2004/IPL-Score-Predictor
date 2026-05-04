import streamlit as st
import pickle
import numpy as np
import pandas as pd  

# Load model & preprocessor
import os

BASE_DIR = os.path.dirname(os.path.abspath(__file__))

model_path = os.path.join(BASE_DIR, "artifacts", "model.pkl")
preprocessor_path = os.path.join(BASE_DIR, "artifacts", "preprocessor.pkl")

model = pickle.load(open(model_path, "rb"))
preprocessor = pickle.load(open(preprocessor_path, "rb"))

st.title("🏏 IPL Score Predictor")

st.subheader("Model Performance")
st.write("R² Score of the model: 0.92")

# Inputs
runs = st.number_input("Current Runs")
wickets = st.number_input("Wickets Fallen", min_value=0, max_value=10)
overs = st.number_input("Overs Completed")

runs_last_5 = st.number_input("Runs in Last 5 Overs")
wickets_last_5 = st.number_input("Wickets in Last 5 Overs")

# Dropdowns
bat_team = st.selectbox("Batting Team", [
    "Mumbai Indians", "Chennai Super Kings", "Royal Challengers Bangalore",
    "Kolkata Knight Riders", "Delhi Capitals", "Rajasthan Royals",
    "Sunrisers Hyderabad", "Punjab Kings"
])

bowl_team = st.selectbox("Bowling Team", [
    "Mumbai Indians", "Chennai Super Kings", "Royal Challengers Bangalore",
    "Kolkata Knight Riders", "Delhi Capitals", "Rajasthan Royals",
    "Sunrisers Hyderabad", "Punjab Kings"
])

venue = st.selectbox("Venue", [
    "Wankhede Stadium", "M Chinnaswamy Stadium", "Eden Gardens",
    "Feroz Shah Kotla", "MA Chidambaram Stadium", "Sawai Mansingh Stadium"
])

# Predict button
if st.button("Predict Score"):

    input_dict = {
        'runs': runs,
        'wickets': wickets,
        'overs': overs,
        'runs_last_5': runs_last_5,
        'wickets_last_5': wickets_last_5,
        'bat_team': bat_team,
        'bowl_team': bowl_team,
        'venue': venue
    }

    input_df = pd.DataFrame([input_dict])

    input_transformed = preprocessor.transform(input_df)

    prediction = model.predict(input_transformed)

    st.success(f"🏏 Predicted Final Score: {int(prediction[0])}")