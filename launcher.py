#!/usr/bin/env python3
"""
Vehicle Price Prediction Application Launcher
This script allows you to choose between running the desktop (PyQt5) or web (Streamlit) version.
"""

import sys
import os
import subprocess

def check_requirements():
    """Check if required packages are installed."""
    try:
        import pandas
        import numpy
        import sklearn
        import joblib
        print("✓ Core ML packages are available")
        return True
    except ImportError as e:
        print(f"✗ Missing required package: {e}")
        print("Please install requirements: pip install -r requirements.txt")
        return False

def check_model_file():
    """Check if the model file exists."""
    model_path = "vehicle_price_model.pkl"
    if os.path.exists(model_path):
        print("✓ Model file found")
        return True
    else:
        print(f"✗ Model file '{model_path}' not found")
        print("Please ensure the trained model file is in the current directory")
        return False

def run_desktop_app():
    """Launch the PyQt5 desktop application."""
    try:
        import PyQt5
        print("✓ PyQt5 is available")
        print("Launching desktop application...")
        subprocess.run([sys.executable, "main.py"])
    except ImportError:
        print("✗ PyQt5 not found. Installing...")
        subprocess.run([sys.executable, "-m", "pip", "install", "PyQt5==5.15.9"])
        print("Launching desktop application...")
        subprocess.run([sys.executable, "main.py"])

def run_web_app():
    """Launch the Streamlit web application."""
    try:
        import streamlit
        print("✓ Streamlit is available")
        print("Launching web application...")
        print("The app will open in your default web browser...")
        subprocess.run([sys.executable, "-m", "streamlit", "run", "simple_app.py"])
    except ImportError:
        print("✗ Streamlit not found. Installing...")
        subprocess.run([sys.executable, "-m", "pip", "install", "streamlit==1.28.0"])
        print("Launching web application...")
        subprocess.run([sys.executable, "-m", "streamlit", "run", "simple_app.py"])

def main():
    """Main launcher function."""
    print("=" * 60)
    print("🚗 VEHICLE PRICE PREDICTION APPLICATION LAUNCHER")
    print("=" * 60)
    
    # Check prerequisites
    print("\nChecking prerequisites...")
    if not check_requirements() or not check_model_file():
        print("\n❌ Prerequisites not met. Please fix the issues above and try again.")
        input("Press Enter to exit...")
        return
    
    print("\n✅ All prerequisites met!")
    
    # Show options
    print("\nChoose your preferred interface:")
    print("1. Desktop Application (PyQt5) - Native GUI interface")
    print("2. Web Application (Streamlit) - Browser-based interface")
    print("3. Exit")
    
    while True:
        try:
            choice = input("\nEnter your choice (1-3): ").strip()
            
            if choice == "1":
                run_desktop_app()
                break
            elif choice == "2":
                run_web_app()
                break
            elif choice == "3":
                print("Goodbye!")
                break
            else:
                print("Invalid choice. Please enter 1, 2, or 3.")
                
        except KeyboardInterrupt:
            print("\n\nGoodbye!")
            break
        except Exception as e:
            print(f"An error occurred: {e}")
            break

if __name__ == "__main__":
    main()
