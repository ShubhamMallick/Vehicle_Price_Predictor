import joblib
import pandas as pd
import datetime
import numpy as np
from sklearn.preprocessing import StandardScaler, OneHotEncoder
from sklearn.compose import ColumnTransformer
from sklearn.pipeline import Pipeline

class PricePredictor:
    def __init__(self, model_path='vehicle_price_model.pkl'):
        """Initialize the price predictor with the trained model."""
        try:
            self.model = joblib.load(model_path)
            print(f"Model loaded successfully from {model_path}")
        except FileNotFoundError:
            print(f"Model file {model_path} not found!")
            self.model = None
        except Exception as e:
            print(f"Error loading model: {str(e)}")
            self.model = None
    
    def preprocess_input(self, input_data):
        """Preprocess the input data for prediction."""
        try:
            # Convert input data to DataFrame
            df = pd.DataFrame(input_data, index=[0])
            
            # Calculate vehicle age
            current_year = datetime.datetime.now().year
            df['age'] = current_year - df['year']
            
            # Ensure all required columns are present with correct data types
            df['cylinders'] = df['cylinders'].astype(int)
            df['doors'] = df['doors'].astype(int)
            df['year'] = df['year'].astype(int)
            df['mileage'] = df['mileage'].astype(float)
            
            return df
            
        except Exception as e:
            print(f"Error in preprocessing: {str(e)}")
            return None
    
    def predict_price(self, input_data):
        """Predict the vehicle price based on input data."""
        if self.model is None:
            print("Model not loaded. Cannot make prediction.")
            return None
        
        try:
            # Preprocess the input data
            processed_data = self.preprocess_input(input_data)
            
            if processed_data is None:
                return None
            
            # Make prediction
            predicted_price = self.model.predict(processed_data)[0]
            
            # Ensure price is positive
            predicted_price = max(0, predicted_price)
            
            return predicted_price
            
        except Exception as e:
            print(f"Error making prediction: {str(e)}")
            return None
    
    def get_model_info(self):
        """Get information about the loaded model."""
        if self.model is None:
            return "No model loaded"
        
        try:
            # Try to get feature names if available
            if hasattr(self.model, 'feature_names_in_'):
                return f"Model loaded with {len(self.model.feature_names_in_)} features"
            else:
                return "Model loaded successfully"
        except:
            return "Model loaded successfully"
