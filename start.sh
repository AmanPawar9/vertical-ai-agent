#!/bin/bash

# Vertical AI Agent - Unix/Linux/macOS Startup Script

echo "Starting Vertical AI Agent..."
echo ""

# Check if virtual environment exists
if [ ! -d "venv" ]; then
    echo "Creating virtual environment..."
    python3 -m venv venv
fi

# Activate virtual environment
source venv/bin/activate

# Check if requirements are installed
pip show fastapi > /dev/null 2>&1
if [ $? -ne 0 ]; then
    echo "Installing dependencies..."
    pip install -r requirements.txt
fi

# Check if .env file exists
if [ ! -f ".env" ]; then
    echo ""
    echo "WARNING: .env file not found!"
    echo "Please copy .env.example to .env and add your OpenAI API key"
    echo ""
    echo "Creating .env from template..."
    cp .env.example .env
    echo "Please edit .env with your OpenAI API key before proceeding"
    read -p "Press Enter to continue..."
fi

# Start FastAPI backend
echo ""
echo "Starting FastAPI backend on http://localhost:8000..."
python -m uvicorn src.main:app --reload --host 0.0.0.0 --port 8000 &
BACKEND_PID=$!

sleep 3

# Start Streamlit frontend
echo "Starting Streamlit frontend on http://localhost:8501..."
streamlit run ui/app.py --server.port=8501 &
FRONTEND_PID=$!

echo ""
echo "========================================"
echo "Vertical AI Agent is starting!"
echo "========================================"
echo ""
echo "Frontend: http://localhost:8501"
echo "API Docs: http://localhost:8000/docs"
echo ""
echo "Press Ctrl+C to stop services"
echo "========================================"

# Wait for both processes
wait $BACKEND_PID $FRONTEND_PID
