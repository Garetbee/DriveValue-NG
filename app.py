import streamlit as st
import pandas as pd
import joblib

# Set up page configurations
st.set_page_config(page_title="DriveValue-NG", page_icon="🚗", layout="centered")

st.title("🚗 DriveValue-NG")
st.write("Enter the car details below to estimate its market value in Nigeria.")

# 1. Load your master model file safely
@st.cache_resource
def load_model():
    return joblib.load('drivevalue_master_model.pkl')

try:
    model = load_model()
except Exception as e:
    st.error(f"Error loading model file: {e}")
    st.stop()

# 2. Setup the text-to-number category mappings 
brand_mapping = {"Toyota": 0, "Honda": 1, "Mercedes-Benz": 2, "Lexus": 3, "Hyundai": 4, "Kia": 5}
model_mapping = {"Camry": 0, "Corolla": 1, "Accord": 2, "Civic": 3, "C300": 4, "E350": 5, "ES350": 6, "Elantra": 7, "Rio": 8}
fuel_mapping = {"Petrol": 0, "Diesel": 1, "Hybrid": 2}
transmission_mapping = {"Automatic": 0, "Manual": 1}
city_mapping = {"Lagos": 0, "Abuja": 1, "Ibadan": 2, "Port Harcourt": 3, "Kano": 4}

# 3. Create the User Interface Form
with st.form("prediction_form"):
    st.subheader("Car Specifications")
    
    col1, col2 = st.columns(2)
    
    with col1:
        brand_selected = st.selectbox("Car Brand", list(brand_mapping.keys()))
        model_selected = st.selectbox("Car Model", list(model_mapping.keys()))
        # FIXED: Variable name changed to mileage_km to match the model feature name exactly
        mileage_km = st.number_input("Mileage (in km)", min_value=0, value=50000, step=1000)
        car_age = st.number_input("Age of Car (in Years)", min_value=0, max_value=50, value=5, step=1)
        
    with col2:
        fuel_selected = st.selectbox("Fuel Type", list(fuel_mapping.keys()))
        transmission_selected = st.selectbox("Transmission Type", list(transmission_mapping.keys()))
        city_selected = st.selectbox("Location / City", list(city_mapping.keys()))

    submit_button = st.form_submit_button("Estimate Selling Price")

# 4. Handle Prediction Logic upon button press
if submit_button:
    # Convert text selections into their corresponding numeric values
    encoded_brand = brand_mapping[brand_selected]
    encoded_model = model_mapping[model_selected]
    encoded_fuel = fuel_mapping[fuel_selected]
    encoded_transmission = transmission_mapping[transmission_selected]
    encoded_city = city_mapping[city_selected]
    
    # FIXED: The column key structure now perfectly matches ['brand', 'model', 'mileage_km', 'car_age', 'fuel_type', 'transmission', 'city']
    input_features = pd.DataFrame([{
        'brand': encoded_brand,
        'model': encoded_model,
        'mileage_km': float(mileage_km),
        'car_age': float(car_age),
        'fuel_type': encoded_fuel,
        'transmission': encoded_transmission,
        'city': encoded_city
    }])
    
    try:
        # Generate model prediction
        predicted_price = model.predict(input_features)[0]
        
        # Display the result formatted nicely in Nigerian Naira
        st.success("### Prediction Success!")
        st.metric(label="Predicted Valuation", value=f"₦ {predicted_price:,.2f}")
        
    except Exception as e:
        st.error(f"Prediction failed: {e}")