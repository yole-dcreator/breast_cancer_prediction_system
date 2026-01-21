@echo off
REM Breast Cancer Prediction System - Quick Start Script (Windows)
REM This script sets up and runs the application

setlocal enabledelayedexpansion

echo.
echo ====================================================================
echo   Breast Cancer Prediction System - Quick Start
echo ====================================================================
echo.

REM Check Python installation
echo Checking Python installation...
python --version >nul 2>&1
if errorlevel 1 (
    echo ERROR: Python is not installed or not in PATH.
    echo Please install Python 3.8+ from https://www.python.org/downloads/
    echo Make sure to check "Add Python to PATH" during installation.
    pause
    exit /b 1
)

python --version
echo [OK] Python found
echo.

REM Create virtual environment if it doesn't exist
if not exist "venv" (
    echo Creating virtual environment...
    python -m venv venv
    if errorlevel 1 (
        echo ERROR: Failed to create virtual environment.
        pause
        exit /b 1
    )
    echo [OK] Virtual environment created
    echo.
) else (
    echo Virtual environment already exists.
)

REM Activate virtual environment
echo Activating virtual environment...
call venv\Scripts\activate.bat
if errorlevel 1 (
    echo ERROR: Failed to activate virtual environment.
    pause
    exit /b 1
)
echo [OK] Virtual environment activated
echo.

REM Upgrade pip
echo Upgrading pip...
python -m pip install --upgrade pip >nul 2>&1
echo [OK] pip upgraded
echo.

REM Install requirements
echo Installing dependencies...
echo This may take a few minutes on first run...
pip install -r requirements.txt
if errorlevel 1 (
    echo ERROR: Failed to install dependencies.
    echo Try running: pip install -r requirements.txt
    pause
    exit /b 1
)
echo [OK] Dependencies installed
echo.

REM Show installed packages
echo.
echo ====================================================================
echo   Installed Packages
echo ====================================================================
pip list
echo.

REM Start the application
echo.
echo ====================================================================
echo   Starting Application...
echo ====================================================================
echo.
echo The application will start in a moment...
echo.
echo Access the application at: http://localhost:5000
echo.
echo To stop the application, press Ctrl+C
echo.
echo ====================================================================
echo.

timeout /t 3

REM Run the Flask app
python app.py

REM Keep window open if app crashes
if errorlevel 1 (
    echo.
    echo ERROR: Application failed to start.
    echo.
    pause
    exit /b 1
)

endlocal
