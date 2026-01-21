#!/bin/bash

# Breast Cancer Prediction System - Quick Start Script (macOS/Linux)
# This script sets up and runs the application

echo ""
echo "===================================================================="
echo "  Breast Cancer Prediction System - Quick Start"
echo "===================================================================="
echo ""

# Check Python installation
echo "Checking Python installation..."
if ! command -v python3 &> /dev/null; then
    echo "ERROR: Python3 is not installed."
    echo "Please install Python 3.8+ from https://www.python.org/downloads/"
    echo ""
    echo "On macOS, you can use: brew install python3"
    echo "On Ubuntu/Debian, you can use: sudo apt-get install python3"
    exit 1
fi

python3 --version
echo "[OK] Python found"
echo ""

# Create virtual environment if it doesn't exist
if [ ! -d "venv" ]; then
    echo "Creating virtual environment..."
    python3 -m venv venv
    if [ $? -ne 0 ]; then
        echo "ERROR: Failed to create virtual environment."
        exit 1
    fi
    echo "[OK] Virtual environment created"
    echo ""
else
    echo "Virtual environment already exists."
fi

# Activate virtual environment
echo "Activating virtual environment..."
source venv/bin/activate
if [ $? -ne 0 ]; then
    echo "ERROR: Failed to activate virtual environment."
    exit 1
fi
echo "[OK] Virtual environment activated"
echo ""

# Upgrade pip
echo "Upgrading pip..."
python -m pip install --upgrade pip > /dev/null 2>&1
echo "[OK] pip upgraded"
echo ""

# Install requirements
echo "Installing dependencies..."
echo "This may take a few minutes on first run..."
pip install -r requirements.txt
if [ $? -ne 0 ]; then
    echo "ERROR: Failed to install dependencies."
    echo "Try running: pip install -r requirements.txt"
    exit 1
fi
echo "[OK] Dependencies installed"
echo ""

# Show installed packages
echo ""
echo "===================================================================="
echo "  Installed Packages"
echo "===================================================================="
pip list
echo ""

# Start the application
echo ""
echo "===================================================================="
echo "  Starting Application..."
echo "===================================================================="
echo ""
echo "The application will start in a moment..."
echo ""
echo "Access the application at: http://localhost:5000"
echo ""
echo "To stop the application, press Ctrl+C"
echo ""
echo "===================================================================="
echo ""

sleep 3

# Run the Flask app
python app.py

# Check if app failed
if [ $? -ne 0 ]; then
    echo ""
    echo "ERROR: Application failed to start."
    echo ""
    exit 1
fi
