import streamlit as st
import joblib
import numpy as np

from alerts import check_alerts
from utils import calculate_health_score
from database import insert_prediction

## Load trained ML model
# model = joblib.load("../models/failure_model.pkl")
import os

model_path = os.path.join(
    os.path.dirname(__file__),
    "..",
    "models",
    "failure_model.pkl"
)

model = joblib.load(model_path)

# Title
st.title("Predictive Equipment Health Monitoring System")

# User Inputs
air_temperature = st.slider(
    "Air Temperature",
    250.0,
    350.0
)

process_temperature = st.slider(
    "Process Temperature",
    250.0,
    400.0
)

rpm = st.slider(
    "Rotational Speed (RPM)",
    500,
    5000
)

torque = st.slider(
    "Torque",
    0.0,
    100.0
)

tool_wear = st.slider(
    "Tool Wear",
    0,
    300
)

# Prepare Input Data
input_data = np.array([
    [
        air_temperature,
        process_temperature,
        rpm,
        torque,
        tool_wear
    ]
])

# Prediction
prediction = model.predict(input_data)

# Health Score
health_score = calculate_health_score(
    air_temperature,
    torque
)

# Show Health Score
st.metric("Equipment Health Score", health_score)

# Alerts
check_alerts(
    air_temperature,
    torque
)

# Predict Button
if st.button("Predict Equipment Status"):

    if prediction[0] == 1:
        st.error("⚠️ Equipment Failure Likely!")
    else:
        st.success("✅ Equipment Healthy")

    # Store in MySQL
    insert_prediction(
        air_temperature,
        process_temperature,
        rpm,
        torque,
        tool_wear,
        int(prediction[0])
    )