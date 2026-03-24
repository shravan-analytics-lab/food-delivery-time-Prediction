import streamlit as st
import pandas as pd
import joblib
import base64

# ==============================
# PAGE CONFIG
# ==============================
st.set_page_config(
    page_title="🚚 Delivery Time Predictor",
    page_icon="⏱️",
    layout="centered"
)

# ==============================
# BACKGROUND IMAGE
# ==============================
def set_bg(image_file):
    with open(image_file, "rb") as f:
        encoded = base64.b64encode(f.read()).decode()

    st.markdown(f"""
        <style>
        .stApp {{
            background-image: url("data:image/jpg;base64,{encoded}");
            background-size: cover;
            background-position: center;
            background-repeat: no-repeat;
            
            
        }}
        </style>
    """, unsafe_allow_html=True)

# 👉 change image path
set_bg("delivery.jfif")

# ==============================
# GLASS UI STYLE
# ==============================
st.markdown("""
<style>

/* Glass effect */
.block-container {
    background: rgba(0,0,0,0.65);
    padding: 2rem;
    border-radius: 15px;
}

/* White text */
h1, h2, h3, h4, h5, h6, p, label, div {
    color: white !important;
}

/* White text */
div {
    color: black !important;
}

/* Inputs */
.stNumberInput input {
    background-color: rgba(255,255,255,0.1);
    color: black !important;
}

/* Dropdowns */
.stSelectbox div {
    color: black !important;
}

/* Button */
.stButton>button {
    background-color: #00c6ff;
    color: white;
    border-radius: 10px;
    height: 3em;
    width: 100%;
    font-size: 18px;
}

.stButton>button:hover {
    background-color: #0072ff;
}

</style>
""", unsafe_allow_html=True)

# ==============================
# LOAD MODEL FILES
# ==============================
model = joblib.load("delivery_time_model.pkl")
scaler = joblib.load("scaler.pkl")
columns = joblib.load("model_columns.pkl")

# ==============================
# TITLE
# ==============================
st.markdown("<h1 style='text-align:center;'>🚚 Delivery Time Prediction</h1>", unsafe_allow_html=True)
st.markdown("<p style='text-align:center;'>Estimate delivery time using Machine Learning</p>", unsafe_allow_html=True)

st.divider()

# ==============================
# INPUT SECTION
# ==============================
st.subheader("📋 Enter Delivery Details")

col1, col2 = st.columns(2)

with col1:
    distance = st.number_input("Distance (km)", min_value=0.1, value=5.0)
    preparation_time = st.number_input("Preparation Time (minutes)", min_value=1, value=20)
    experience = st.number_input("Courier Experience (years)", min_value=0.0, value=2.0)

with col2:
    traffic = st.selectbox("Traffic Level", ["Low", "Medium", "High"])
    weather = st.selectbox("Weather", ["Clear", "Foggy", "Rainy", "Snowy", "Windy"])
    time_of_day = st.selectbox("Time of Day", ["Morning", "Afternoon", "Evening", "Night"])
    vehicle = st.selectbox("Vehicle Type", ["Bike", "Car", "Scooter"])

st.divider()

# ==============================
# PREDICTION
# ==============================
if st.button("🚀 Predict Delivery Time"):

    input_df = pd.DataFrame({
        "distance_km": [distance],
        "preparation_time_min": [preparation_time],
        "courier_experience_yrs": [experience],
        "weather": [weather],
        "traffic_level": [traffic],
        "time_of_day": [time_of_day],
        "vehicle_type": [vehicle]
    })

    # One-hot encoding
    input_df = pd.get_dummies(input_df)

    # Match training columns
    for col in columns:
        if col not in input_df.columns:
            input_df[col] = 0

    input_df = input_df[columns]

    # Scaling
    input_scaled = scaler.transform(input_df)

    # Prediction
    prediction = model.predict(input_scaled)[0]

    st.divider()

    st.success(f"⏱️ Estimated Delivery Time: {prediction:.2f} minutes")

    # Smart feedback
    if prediction < 30:
        st.info("🚀 Fast delivery expected!")
    elif prediction < 60:
        st.warning("⚠️ Moderate delivery time.")
    else:
        st.error("🐢 Delivery might be delayed!")