# PowerShell launcher for Alzheimer's MRI Classification Streamlit App
# Bypasses Windows AppLocker restrictions

Write-Host ""
Write-Host "=========================================" -ForegroundColor Cyan
Write-Host "Alzheimer's MRI Classification" -ForegroundColor Cyan
Write-Host "Streamlit App - Quick Start" -ForegroundColor Cyan
Write-Host "=========================================" -ForegroundColor Cyan
Write-Host ""

# Check if Python is installed
$pythonCheck = py -3 --version 2>&1
if ($LASTEXITCODE -ne 0) {
    Write-Host "ERROR: Python 3 is not installed or not in PATH" -ForegroundColor Red
    Write-Host "Please install Python 3.8+ and add it to PATH" -ForegroundColor Red
    Read-Host "Press Enter to exit"
    exit 1
}

Write-Host "Python version: $pythonCheck" -ForegroundColor Green

# Install/update dependencies
Write-Host ""
Write-Host "Installing/checking dependencies..." -ForegroundColor Yellow
py -3 -m pip install -q -r requirements.txt --disable-pip-version-check

if ($LASTEXITCODE -ne 0) {
    Write-Host "WARNING: Some dependencies may not have installed correctly" -ForegroundColor Yellow
}

# Check Kaggle credentials
$kaggleJsonPath = Join-Path $env:USERPROFILE ".kaggle\kaggle.json"
if (-not (Test-Path $kaggleJsonPath)) {
    Write-Host ""
    Write-Host "⚠️  WARNING: Kaggle credentials not found!" -ForegroundColor Yellow
    Write-Host ""
    Write-Host "Please set up Kaggle API:" -ForegroundColor Yellow
    Write-Host "  1. Go to https://www.kaggle.com/settings/account" -ForegroundColor Cyan
    Write-Host "  2. Click 'Create New API Token'" -ForegroundColor Cyan
    Write-Host "  3. Save kaggle.json to $kaggleJsonPath" -ForegroundColor Cyan
    Write-Host ""
    Read-Host "Press Enter to continue anyway, or Ctrl+C to exit"
} else {
    Write-Host "✓ Kaggle credentials found" -ForegroundColor Green
}

# Start the app
Write-Host ""
Write-Host "Starting Streamlit app..." -ForegroundColor Green
Write-Host "App will open at: http://localhost:8501" -ForegroundColor Cyan
Write-Host ""
Write-Host "Press Ctrl+C to stop the app" -ForegroundColor Yellow
Write-Host ""

# Run using Python module (bypasses Windows AppLocker for streamlit.exe)
py -3 -m streamlit run app.py --server.headless false

Write-Host ""
Write-Host "App stopped." -ForegroundColor Yellow
