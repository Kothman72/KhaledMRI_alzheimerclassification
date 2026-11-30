#!/bin/bash
# Quick start script for Alzheimer's MRI Classification Streamlit App
# For macOS and Linux

set -e

echo ""
echo "========================================="
echo "Alzheimer's MRI Classification"
echo "Streamlit App - Quick Start"
echo "========================================="
echo ""

# Check if Python is installed
if ! command -v python3 &> /dev/null; then
    echo "ERROR: Python 3 is not installed or not in PATH"
    echo "Please install Python 3.8+ using:"
    echo "  macOS: brew install python3"
    echo "  Linux: sudo apt-get install python3 python3-pip"
    exit 1
fi

echo "Python version: $(python3 --version)"
echo ""

# Install requirements
echo "Installing dependencies..."
python3 -m pip install -q -r requirements.txt

# Check Kaggle credentials
if [ ! -f "$HOME/.kaggle/kaggle.json" ]; then
    echo ""
    echo "⚠️  WARNING: Kaggle credentials not found!"
    echo ""
    echo "Please set up Kaggle API:"
    echo "  1. Go to https://www.kaggle.com/settings/account"
    echo "  2. Click 'Create New API Token'"
    echo "  3. Save kaggle.json to $HOME/.kaggle/"
    echo ""
    echo "Then run:"
    echo "  chmod 600 ~/.kaggle/kaggle.json"
    echo ""
    read -p "Press Enter to continue anyway, or Ctrl+C to exit..."
else
    echo "✓ Kaggle credentials found at $HOME/.kaggle/kaggle.json"
fi

echo ""
echo "Starting Streamlit app..."
echo "App will open at: http://localhost:8501"
echo ""
echo "Press Ctrl+C to stop the app"
echo ""

python3 -m streamlit run app.py
