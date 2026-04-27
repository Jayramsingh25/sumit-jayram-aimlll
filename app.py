import streamlit as st
import pandas as pd
import joblib

# Load trained model
model = joblib.load('/content/traffic_model.pkl')

st.set_page_config(page_title="Traffic Signal Optimizer", layout="centered")

st.title("🚦 Smart Traffic Signal Optimization")
st.write("Predict optimized green signal time using real-time inputs")

# --- User Inputs ---
hour = st.slider("Hour of Day", 0, 23, 12)

lane_id = st.selectbox("Lane ID", ['Lane_1', 'Lane_2', 'Lane_3', 'Lane_4'])

lane_length = st.number_input("Lane Length (meters)", min_value=50, max_value=1000, value=200)

vehicle_count = st.number_input("Vehicle Count", min_value=0, max_value=500, value=50)

avg_speed = st.number_input("Average Speed (km/h)", min_value=0, max_value=120, value=40)

ambulance = st.selectbox("Ambulance Present", [0, 1])

weather = st.selectbox("Weather Condition", ['Clear', 'Rainy', 'Foggy'])

# --- Prediction ---
if st.button("Predict Green Time"):

    input_data = pd.DataFrame({
        'Hour': [hour],
        'Lane_ID': [lane_id],
        'Lane_Length_m': [lane_length],
        'Vehicle_Count': [vehicle_count],
        'Avg_Speed_kmh': [avg_speed],
        'Ambulance_Present': [ambulance],
        'Weather': [weather]
    })

    prediction = model.predict(input_data)

    st.success(f"⏱️ Optimized Green Signal Time: {prediction[0]:.2f} seconds")