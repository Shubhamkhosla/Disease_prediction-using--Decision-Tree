import streamlit as st
import joblib
import numpy as np

# Load model
model = joblib.load("decision_tree_model.pkl")

st.set_page_config(
    page_title="Disease Risk Prediction",
    page_icon="🩺",
    layout="centered"
)

st.title("🩺 Disease Risk Prediction System")
st.write("Enter your health details below to predict disease risk.")

st.markdown("---")

# User Inputs
age = st.number_input("Age", min_value=1, max_value=120, value=30)

gender = st.selectbox(
    "Gender",
    ["Female", "Male"]
)

bmi = st.number_input("BMI", min_value=10.0, max_value=60.0, value=25.0)

daily_steps = st.number_input(
    "Daily Steps",
    min_value=0,
    max_value=50000,
    value=5000
)

sleep_hours = st.number_input(
    "Sleep Hours",
    min_value=0.0,
    max_value=24.0,
    value=7.0
)

water_intake = st.number_input(
    "Water Intake (Litres)",
    min_value=0.0,
    max_value=10.0,
    value=2.5
)

calories = st.number_input(
    "Calories Consumed",
    min_value=500,
    max_value=6000,
    value=2000
)

smoker = st.selectbox(
    "Smoker",
    ["No", "Yes"]
)

alcohol = st.selectbox(
    "Alcohol Consumption",
    ["No", "Yes"]
)

resting_hr = st.number_input(
    "Resting Heart Rate",
    min_value=30,
    max_value=200,
    value=70
)

systolic_bp = st.number_input(
    "Systolic BP",
    min_value=70,
    max_value=250,
    value=120
)

diastolic_bp = st.number_input(
    "Diastolic BP",
    min_value=40,
    max_value=150,
    value=80
)

cholesterol = st.number_input(
    "Cholesterol",
    min_value=100,
    max_value=400,
    value=180
)

family_history = st.selectbox(
    "Family History of Disease",
    ["No", "Yes"]
)

# ---------------- Encoding ---------------- #

# Change these values according to your LabelEncoder
gender_encoded = 1 if gender == "Male" else 0

smoker = 1 if smoker == "Yes" else 0
alcohol = 1 if alcohol == "Yes" else 0
family_history = 1 if family_history == "Yes" else 0

# ---------------- Prediction ---------------- #

if st.button("Predict Disease Risk"):

    input_data = np.array([[
        age,
        gender_encoded,
        bmi,
        daily_steps,
        sleep_hours,
        water_intake,
        calories,
        smoker,
        alcohol,
        resting_hr,
        systolic_bp,
        diastolic_bp,
        cholesterol,
        family_history
    ]])

    prediction = model.predict(input_data)

    st.markdown("---")

    if prediction[0] == 1:
        st.error("⚠️ High Disease Risk")
    else:
        st.success("✅ Low Disease Risk")