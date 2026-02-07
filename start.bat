@echo off
REM Vertical AI Agent - Windows Startup Script

echo Starting Vertical AI Agent...
echo.

REM Check if virtual environment exists
if not exist "venv" (
    echo Creating virtual environment...
    python -m venv venv
)

REM Activate virtual environment
call venv\Scripts\activate.bat

REM Check if requirements are installed
pip show fastapi >nul 2>&1
if errorlevel 1 (
    echo Installing dependencies...
    pip install -r requirements.txt
)

REM Check if .env file exists
if not exist ".env" (
    echo.
    echo WARNING: .env file not found!
    echo Please copy .env.example to .env and add your OpenAI API key
    echo.
    echo Creating .env from template...
    copy .env.example .env
    echo Please edit .env with your OpenAI API key before proceeding
    pause
)

REM Start FastAPI backend in background
echo.
echo Starting FastAPI backend on http://localhost:8000...
start "Vertical AI - Backend" cmd /k python -m uvicorn src.main:app --reload --host 0.0.0.0 --port 8000

timeout /t 3

REM Start Streamlit frontend
echo Starting Streamlit frontend on http://localhost:8501...
start "" cmd /k streamlit run ui/app.py --server.port=8501

echo.
echo ========================================
echo Vertical AI Agent is starting!
echo ========================================
echo.
echo Frontend: http://localhost:8501
echo API Docs: http://localhost:8000/docs
echo.
echo Press Ctrl+C in any window to stop services
echo ========================================
