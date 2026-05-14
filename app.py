import streamlit as st
import pandas as pd
import joblib

# Load the model
@st.cache_resource
def load_model():
    return joblib.load('drivevalue_master_model.pkl')

model = load_model()

st.set_page_config(page_title="DriveValue Car Price Predictor", layout="centered")

st.title("🚗 DriveValue: Car Price Predictor")
st.write("Enter the car details below to estimate its market value.")

# Create the layout with columns
col1, col2 = st.columns(2)

with col1:
    brand = st.text_input("Brand (e.g., Toyota)", value="Toyota")
    car_model = st.text_input("Model (e.g., Corolla)", value="Corolla")
    mileage = st.number_input("Mileage (km)", min_value=0, value=50000, step=1000)

with col2:
    car_age = st.number_input("Car Age (years)", min_value=0, max_value=50, value=5)
    fuel_type = st.selectbox("Fuel Type", ["Petrol", "Diesel", "Electric", "CNG", "LPG"])
    transmission = st.selectbox("Transmission", ["Manual", "Automatic"])
    city = st.text_input("City", value="New York")

st.divider()

if st.button("Estimate Price", type="primary"):
    # Prepare input data into the exact format the model expects
    input_dict = {
        'brand': brand,
        'model': car_model,
        'mileage_km': mileage,
        'car_age': car_age,
        'fuel_type': fuel_type,
        'transmission': transmission,
        'city': city
    }
    
    input_df = pd.DataFrame([input_dict])
    
    try:
        prediction = model.predict(input_df)
        st.balloons()
        st.success(f"### Estimated Market Value: ${prediction[0]:,.2f}")
    except Exception as e:
        st.error(f"An error occurred during prediction: {e}")
        st.info("""
            **Note on Preprocessing:** Standard Random Forest models usually require categorical strings (like Brand or City) 
            to be converted into numbers (Encoding) before prediction. If this model was not 
            saved as part of a Pipeline, you may need to apply the same Encoders used during training 
            to the input data above.
        """)

st.sidebar.title("About")
st.sidebar.info("This app uses a Machine Learning model to predict car prices based on mileage, age, and specifications.")