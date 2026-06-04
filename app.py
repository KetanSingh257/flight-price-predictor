import streamlit as st
import pandas as pd
import joblib


# PAGE CONFIG

st.set_page_config(
    page_title="Flight Price Predictor",
    page_icon="✈️",
    layout="centered"
)


# LOAD MODEL


saved = joblib.load("flight_price_model.pkl")

model = saved["model"]
columns = saved["columns"]


# SIDEBAR


with st.sidebar:
    st.title("✈️ Flight Price Predictor")

    st.markdown("---")

    st.subheader("📊 Model Performance")

    st.metric("R² Score", "0.9848")
    st.metric("MAE", "1085")
    st.metric("RMSE", "2798")

    st.markdown("---")

    st.subheader("🛠 Tech Stack")

    st.write("""
    - Python
    - Pandas
    - Scikit-Learn
    - Random Forest
    - Streamlit
    """)

    st.markdown("---")

    st.caption("Created by Ketan")


# MAIN HEADER


st.title("✈️ Flight Price Prediction")

st.markdown(
    """
    Predict airline ticket prices using a Machine Learning model trained on
    historical flight data.
    """
)

st.markdown("---")


# INPUTS


col1, col2 = st.columns(2)

with col1:
    airline = st.selectbox(
        "Airline",
        [
            "AirAsia",
            "Air India",
            "GO_FIRST",
            "Indigo",
            "SpiceJet",
            "Vistara"
        ]
    )

with col2:
    travel_class = st.selectbox(
        "Class",
        [
            "Business",
            "Economy"
        ]
    )

source_city = st.selectbox(
    "Source City",
    [
        "Bangalore",
        "Chennai",
        "Delhi",
        "Hyderabad",
        "Kolkata",
        "Mumbai"
    ]
)

destination_city = st.selectbox(
    "Destination City",
    [
        "Bangalore",
        "Chennai",
        "Delhi",
        "Hyderabad",
        "Kolkata",
        "Mumbai"
    ]
)

col3, col4 = st.columns(2)

with col3:
    departure_time = st.selectbox(
        "Departure Time",
        [
            "Afternoon",
            "Early_Morning",
            "Morning",
            "Evening",
            "Night",
            "Late_Night"
        ]
    )

with col4:
    arrival_time = st.selectbox(
        "Arrival Time",
        [
            "Afternoon",
            "Early_Morning",
            "Morning",
            "Evening",
            "Night",
            "Late_Night"
        ]
    )

stops = st.selectbox(
    "Stops",
    [
        "one",
        "zero",
        "two_or_more"
    ]
)

col5, col6 = st.columns(2)

with col5:
    duration = st.number_input(
        "Duration (Hours)",
        min_value=0.5,
        max_value=50.0,
        value=2.0
    )

with col6:
    days_left = st.number_input(
        "Days Left Before Departure",
        min_value=1,
        max_value=365,
        value=15
    )





st.markdown("---")

st.info(
    f"🛫 {source_city}  ➜  🛬 {destination_city}"
)


# VALIDATION


if source_city == destination_city:
    st.error("Source and Destination cities cannot be the same.")
    st.stop()


# PREDICT BUTTON


if st.button("🔮 Predict Flight Price", use_container_width=True):

    input_data = pd.DataFrame(
        0,
        index=[0],
        columns=columns
    )

    input_data["duration"] = duration
    input_data["days_left"] = days_left

    airline_col = f"airline_{airline}"
    if airline_col in input_data.columns:
        input_data[airline_col] = 1

    source_col = f"source_city_{source_city}"
    if source_col in input_data.columns:
        input_data[source_col] = 1

    dest_col = f"destination_city_{destination_city}"
    if dest_col in input_data.columns:
        input_data[dest_col] = 1

    dep_col = f"departure_time_{departure_time}"
    if dep_col in input_data.columns:
        input_data[dep_col] = 1

    arr_col = f"arrival_time_{arrival_time}"
    if arr_col in input_data.columns:
        input_data[arr_col] = 1

    stop_col = f"stops_{stops}"
    if stop_col in input_data.columns:
        input_data[stop_col] = 1

    if travel_class == "Economy":
        input_data["class_Economy"] = 1

    prediction = model.predict(input_data)[0]

    st.markdown("## 💰 Predicted Ticket Price")

    st.markdown(
        f"""
        <div style="
            background: linear-gradient(90deg,#00c853,#00e676);
            padding:20px;
            border-radius:15px;
            text-align:center;
            color:black;
            font-size:32px;
            font-weight:bold;">
            ₹ {prediction:,.0f}
        </div>
        """,
        unsafe_allow_html=True
    )

    st.markdown("### ✈️ Flight Summary")

    st.success(
        f"""
        Airline: {airline}

        Route: {source_city} ➜ {destination_city}

        Class: {travel_class}

        Duration: {duration} Hours

        Stops: {stops}

        Days Left: {days_left}
        """
    )

# FOOTER

st.markdown("---")

st.caption(
    "Machine Learning Flight Price Prediction Project | Random Forest Regressor"
)