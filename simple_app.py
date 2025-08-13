import streamlit as st
import pandas as pd
import joblib
import datetime
import numpy as np

# Page configuration
st.set_page_config(
    page_title="Vehicle Price Predictor",
    page_icon="🚗",
    layout="centered"
)

# Load the trained model
@st.cache_resource
def load_model():
    try:
        model = joblib.load('vehicle_price_model.pkl')
        st.success("✅ Model loaded successfully!")
        return model
    except Exception as e:
        st.error(f"❌ Error loading model: {e}")
        return None

# Function to preprocess input data
def preprocess_input(input_data):
    try:
        df = pd.DataFrame(input_data, index=[0])
        
        # Calculate vehicle age
        current_year = datetime.datetime.now().year
        df['age'] = current_year - df['year']
        
        return df
    except Exception as e:
        st.error(f"Error preprocessing data: {e}")
        return None

# Main app
def main():
    st.title("🚗 Vehicle Price Predictor")
    st.write("Enter vehicle details to get a price prediction")
    
    # Load model
    model = load_model()
    
    if model is None:
        st.stop()
    
    # Create input form
    st.header("Vehicle Details")
    
    # Basic vehicle info
    col1, col2 = st.columns(2)
    
    with col1:
        make = st.text_input("Make", value="Toyota", help="e.g., Toyota, Ford, Honda")
        model_name = st.text_input("Model", value="Camry", help="e.g., Camry, F-150, Civic")
        year = st.number_input("Year", min_value=1980, max_value=2025, value=2020)
        cylinders = st.selectbox("Cylinders", [4, 6, 8, 10, 12], index=0)
    
    with col2:
        fuel = st.selectbox("Fuel Type", ["Gasoline", "Diesel", "Electric", "Hybrid"], index=0)
        mileage = st.number_input("Mileage", min_value=0, max_value=500000, value=25000)
        transmission = st.selectbox("Transmission", ["Automatic", "Manual"], index=0)
        body = st.selectbox("Body Style", ["Sedan", "SUV", "Truck", "Coupe", "Hatchback"], index=0)
    
    # Additional details
    st.subheader("Additional Details")
    
    col3, col4 = st.columns(2)
    
    with col3:
        trim = st.text_input("Trim Level", value="LE", help="e.g., LE, XLT, LTZ")
        doors = st.selectbox("Number of Doors", [2, 4, 5], index=1)
        exterior_color = st.selectbox("Exterior Color", ["White", "Black", "Silver", "Gray", "Blue", "Red"], index=0)
    
    with col4:
        interior_color = st.selectbox("Interior Color", ["Black", "Gray", "Beige", "Brown"], index=0)
        drivetrain = st.selectbox("Drivetrain", ["Front-wheel Drive", "Rear-wheel Drive", "All-wheel Drive", "4WD"], index=0)
    
    # Predict button
    if st.button("🔮 Predict Price", type="primary"):
        try:
            # Prepare input data
            input_data = {
                'make': make,
                'model': model_name,
                'year': year,
                'cylinders': cylinders,
                'fuel': fuel,
                'mileage': mileage,
                'transmission': transmission,
                'trim': trim,
                'body': body,
                'doors': doors,
                'exterior_color': exterior_color,
                'interior_color': interior_color,
                'drivetrain': drivetrain
            }
            
            # Show input data for debugging
            st.write("Input data:")
            st.json(input_data)
            
            # Preprocess input
            input_df = preprocess_input(input_data)
            
            if input_df is not None:
                st.write("Preprocessed data shape:", input_df.shape)
                st.write("Preprocessed data:")
                st.dataframe(input_df)
                
                # Make prediction
                predicted_price = model.predict(input_df)[0]
                
                # Display result
                st.success(f"### 💰 Predicted Price: ${predicted_price:,.2f}")
                
                # Show vehicle summary
                st.info(f"**{year} {make} {model_name}** - {mileage:,} miles")
                
        except Exception as e:
            st.error(f"❌ Prediction failed: {str(e)}")
            st.error("Please check your inputs and try again")
    
    # Sample data section
    st.divider()
    st.subheader("📝 Sample Data")
    
    sample_col1, sample_col2 = st.columns(2)
    
    with sample_col1:
        st.info("""
        **SUV Example:**
        - Make: Ford
        - Model: Explorer  
        - Year: 2019
        - Cylinders: 6
        - Fuel: Gasoline
        - Mileage: 45,000
        """)
    
    with sample_col2:
        st.info("""
        **Sedan Example:**
        - Make: Toyota
        - Model: Camry
        - Year: 2020
        - Cylinders: 4
        - Fuel: Gasoline
        - Mileage: 25,000
        """)

if __name__ == "__main__":
    main()
