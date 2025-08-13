# 🚗 Vehicle Price Prediction Application

A comprehensive machine learning application that predicts vehicle prices based on various specifications. The application offers both desktop (PyQt5) and web (Streamlit) interfaces.

## 📋 Features

- **Dual Interface**: Choose between desktop GUI or web-based interface
- **Machine Learning**: Uses trained Random Forest model for accurate predictions
- **User-Friendly**: Intuitive forms with validation and error handling
- **Comprehensive Input**: Supports 13+ vehicle attributes for prediction
- **Real-time Results**: Instant price predictions with formatted output

## 🏗️ Project Structure

```
Vehicle Price Prediction/
├── launcher.py          # Main application launcher
├── main.py             # PyQt5 desktop application entry point
├── simple_app.py       # Streamlit web application (simplified)
├── model.py            # Machine learning model wrapper
├── requirements.txt    # Python dependencies
├── vehicle_price_model.pkl  # Trained ML model
├── dataset.csv         # Training dataset
├── run_app.bat         # Windows batch launcher
└── README.md           # This file
```

## 🚀 Quick Start

### Option 1: Use the Launcher (Recommended)
```bash
python launcher.py
```
The launcher will:
- Check all prerequisites
- Let you choose between desktop or web interface
- Automatically install missing dependencies
- Launch your preferred interface

### Option 2: Direct Launch

**Desktop Application:**
```bash
python main.py
```

**Web Application:**
```bash
streamlit run simple_app.py
```

## 📦 Installation

1. **Clone or download the project files**

2. **Install dependencies:**
   ```bash
   pip install -r requirements.txt
   ```

3. **Ensure model file exists:**
   - The `vehicle_price_model.pkl` file should be in the project directory
   - This contains the trained Random Forest model

4. **Run the application:**
   ```bash
   python launcher.py
   ```

## 💻 Interface Options

### Desktop Application (PyQt5)
- **Native GUI**: Clean, responsive desktop interface
- **Form-based Input**: Organized input fields with validation
- **Instant Results**: Real-time price prediction display
- **Professional Styling**: Custom QSS styling for better UX

### Web Application (Streamlit)
- **Browser-based**: Accessible from any device with a web browser
- **Interactive Forms**: Dynamic input validation and feedback
- **Sample Data**: Pre-filled examples for quick testing
- **Responsive Design**: Works on desktop and mobile devices

## 🔧 Input Parameters

The application accepts the following vehicle specifications:

| Parameter | Type | Description | Example |
|-----------|------|-------------|---------|
| Make | Text | Vehicle manufacturer | Toyota, Ford, BMW |
| Model | Text | Vehicle model name | Camry, F-150, X3 |
| Year | Integer | Manufacturing year | 2020 |
| Cylinders | Integer | Engine cylinders | 4, 6, 8 |
| Fuel Type | Selection | Fuel system | Gasoline, Diesel, Electric |
| Mileage | Float | Vehicle mileage | 25000.0 |
| Transmission | Selection | Transmission type | Automatic, Manual |
| Trim | Text | Trim level | LE, XLT, Sport |
| Body Style | Selection | Vehicle body type | Sedan, SUV, Truck |
| Doors | Integer | Number of doors | 2, 4, 5 |
| Exterior Color | Selection | Paint color | White, Black, Silver |
| Interior Color | Selection | Interior color | Black, Gray, Beige |
| Drivetrain | Selection | Drive system | FWD, RWD, AWD, 4WD |

## 🤖 Model Information

- **Algorithm**: Random Forest Regressor
- **Training Data**: Historical vehicle sales data
- **Features**: 13+ vehicle specifications
- **Performance**: Optimized for accuracy and speed
- **Preprocessing**: Automatic feature engineering and scaling

## 🛠️ Technical Details

### Dependencies
- **pandas**: Data manipulation and analysis
- **numpy**: Numerical computing
- **scikit-learn**: Machine learning algorithms
- **joblib**: Model serialization
- **PyQt5**: Desktop GUI framework
- **streamlit**: Web application framework

### Architecture
- **Model Layer**: `model.py` - Handles ML model operations
- **UI Layer**: `main.py` (desktop) / `simple_app.py` (web) - User interfaces
- **Launcher Layer**: `launcher.py` - Unified application entry point

## 🔍 Usage Examples

### Desktop Application
1. Launch with `python launcher.py` and select option 1
2. Fill in vehicle specifications in the form
3. Click "Predict Price" button
4. View the predicted price in the results section

### Web Application
1. Launch with `python launcher.py` and select option 2
2. Fill in the form fields in your browser
3. Click "Predict Price" button
4. View results and input summary

## 🐛 Troubleshooting

### Common Issues

**Model file not found:**
- Ensure `vehicle_price_model.pkl` is in the project directory
- Check file permissions

**Import errors:**
- Run `pip install -r requirements.txt`
- Use the launcher which auto-installs dependencies

**PyQt5 issues on some systems:**
- Try using the web interface instead
- Install PyQt5 manually: `pip install PyQt5==5.15.9`

**Streamlit port conflicts:**
- Streamlit will automatically find an available port
- Check the terminal output for the correct URL

## 📊 Model Performance

The trained model provides reliable price predictions based on:
- Historical vehicle data analysis
- Feature importance optimization
- Cross-validation testing
- Real-world price correlation

## 🤝 Contributing

To extend or modify the application:
1. Follow the existing code structure
2. Test both desktop and web interfaces
3. Update requirements.txt for new dependencies
4. Maintain backward compatibility

## 📄 License

This project is for educational and demonstration purposes.

## 📞 Support

For issues or questions:
1. Check the troubleshooting section
2. Verify all dependencies are installed
3. Ensure the model file is present and accessible

---

**Happy Predicting! 🚗💰**
