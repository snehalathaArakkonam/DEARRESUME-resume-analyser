#!/bin/bash

# DEAR RESUME - Quick Start Script for macOS/Linux

echo ""
echo "╔════════════════════════════════════════════════════════════╗"
echo "║          DEAR RESUME - Resume Analyzer                     ║"
echo "║        Make Your Resume Irresistible ✨                    ║"
echo "╚════════════════════════════════════════════════════════════╝"
echo ""

# Check if Python is installed
if ! command -v python3 &> /dev/null; then
    echo "ERROR: Python 3 is not installed"
    echo "Please install Python 3.8+ from https://www.python.org"
    exit 1
fi

echo "[1/4] Checking Python installation..."
python3 --version

# Check if venv exists
if [ ! -d "venv" ]; then
    echo ""
    echo "[2/4] Creating virtual environment..."
    python3 -m venv venv
    if [ $? -ne 0 ]; then
        echo "ERROR: Failed to create virtual environment"
        exit 1
    fi
else
    echo "[2/4] Virtual environment already exists"
fi

echo ""
echo "[3/4] Activating virtual environment..."
source venv/bin/activate

echo ""
echo "[4/4] Installing dependencies..."
python3 -m pip install --upgrade pip -q 2>/dev/null
pip install -r requirements.txt -q

if [ $? -ne 0 ]; then
    echo "ERROR: Failed to install dependencies"
    echo "Try running: pip install -r requirements.txt"
    exit 1
fi

echo ""
echo "╔════════════════════════════════════════════════════════════╗"
echo "║              Setup Complete! ✅                            ║"
echo "║                                                            ║"
echo "║  Starting DEAR RESUME...                                  ║"
echo "║  The app will open at http://localhost:8501               ║"
echo "║                                                            ║"
echo "║  To stop the app: Press Ctrl+C                            ║"
echo "╚════════════════════════════════════════════════════════════╝"
echo ""

streamlit run app.py
