@echo off
REM DEAR RESUME - Quick Start Script for Windows

echo.
echo ╔════════════════════════════════════════════════════════════╗
echo ║          DEAR RESUME - Resume Analyzer                     ║
echo ║        Make Your Resume Irresistible ✨                    ║
echo ╚════════════════════════════════════════════════════════════╝
echo.

REM Check if Python is installed
python --version >nul 2>&1
if errorlevel 1 (
    echo ERROR: Python is not installed or not in PATH
    echo Please install Python 3.8+ from https://www.python.org
    pause
    exit /b 1
)

echo [1/4] Checking Python installation...
python --version

REM Check if venv exists
if not exist "venv" (
    echo.
    echo [2/4] Creating virtual environment...
    python -m venv venv
    if errorlevel 1 (
        echo ERROR: Failed to create virtual environment
        pause
        exit /b 1
    )
) else (
    echo [2/4] Virtual environment already exists
)

echo.
echo [3/4] Activating virtual environment...
call venv\Scripts\activate.bat

echo.
echo [4/4] Installing dependencies...
python -m pip install --upgrade pip -q
pip install -r requirements.txt -q

if errorlevel 1 (
    echo ERROR: Failed to install dependencies
    pause
    exit /b 1
)

echo.
echo ╔════════════════════════════════════════════════════════════╗
echo ║              Setup Complete! ✅                            ║
echo ║                                                            ║
echo ║  Starting DEAR RESUME...                                  ║
echo ║  The app will open at http://localhost:8501               ║
echo ║                                                            ║
echo ║  To stop the app: Press Ctrl+C                            ║
echo ╚════════════════════════════════════════════════════════════╝
echo.

streamlit run app.py
