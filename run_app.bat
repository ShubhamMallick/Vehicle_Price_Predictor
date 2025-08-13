@echo off
echo ========================================
echo Vehicle Price Prediction Application
echo ========================================
echo.

REM Check if Python is installed
python --version >nul 2>&1
if errorlevel 1 (
    echo Python is not installed or not in PATH
    echo Please install Python and try again
    pause
    exit /b 1
)

REM Run the launcher
python launcher.py

pause
