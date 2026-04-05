@echo off
REM =====================================================
REM Start Backend Server Script - Windows
REM =====================================================

title NL2SQL Backend Server
echo 🚀 Starting NL2SQL Backend Server
echo ==================================
echo.

REM Check if virtual environment exists
if not exist "backend\venv" (
    echo [ERROR] Virtual environment not found. Please run setup.bat first
    pause
    exit /b 1
)

REM Activate virtual environment
echo [INFO] Activating virtual environment...
cd backend
call venv\Scripts\activate.bat

REM Check .env file
if not exist ".env" (
    echo [WARNING] .env file not found. Please create one with your GOOGLE_API_KEY
    pause
    exit /b 1
)

REM Start server
echo.
echo [SUCCESS] Starting FastAPI server on http://localhost:8000
echo [INFO] API Documentation: http://localhost:8000/docs
echo.
echo Press Ctrl+C to stop the server
echo.

REM Run with uvicorn
uvicorn app.main:app --reload --host 0.0.0.0 --port 8000

REM If uvicorn fails, try with python
if errorlevel 1 (
    echo [WARNING] Uvicorn failed, trying with python...
    python run.py
)

pause