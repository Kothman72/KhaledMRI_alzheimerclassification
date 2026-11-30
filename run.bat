@echo off
REM Quick start script for Alzheimer's MRI Classification Streamlit App

echo.
echo =========================================
echo Alzheimer's MRI Classification
echo Streamlit App - Quick Start
echo =========================================
echo.

REM Check if Python is installed
python --version >nul 2>&1
if %errorlevel% neq 0 (
    echo ERROR: Python is not installed or not in PATH
    echo Please install Python 3.8+ and add it to PATH
    pause
    exit /b 1
)

REM Install requirements
echo Installing dependencies...
pip install -r requirements.txt --quiet
if %errorlevel% neq 0 (
    echo ERROR: Failed to install dependencies
    pause
    exit /b 1
)

REM Check Kaggle credentials
if not exist "%USERPROFILE%\.kaggle\kaggle.json" (
    echo.
    echo WARNING: Kaggle credentials not found!
    echo.
    echo Please set up Kaggle API:
    echo 1. Go to https://www.kaggle.com/settings/account
    echo 2. Click "Create New API Token"
    echo 3. Save kaggle.json to %USERPROFILE%\.kaggle\
    echo.
    pause
)

REM Start the app
echo.
echo Starting Streamlit app...
echo App will open at: http://localhost:8501
echo.
echo Press Ctrl+C to stop the app
echo.

py -3 -m streamlit run app.py

pause
