@echo off
REM =====================================================
REM Setup Script for NL2SQL Assistant - Windows
REM =====================================================

title NL2SQL Assistant Setup
echo 🚀 NL2SQL Assistant Setup Script (Windows)
echo ==============================================
echo.

REM Step 1: Check Python
echo [INFO] Checking Python version...
python --version >nul 2>&1
if errorlevel 1 (
    echo [ERROR] Python not found. Please install Python 3.10+
    pause
    exit /b 1
)
python --version
echo [SUCCESS] Python found

REM Step 2: Check Node.js
echo [INFO] Checking Node.js version...
node --version >nul 2>&1
if errorlevel 1 (
    echo [ERROR] Node.js not found. Please install Node.js 18+
    pause
    exit /b 1
)
node --version
echo [SUCCESS] Node.js found

REM Step 3: Create virtual environment
echo [INFO] Creating Python virtual environment...
cd backend
python -m venv venv
call venv\Scripts\activate.bat
echo [SUCCESS] Virtual environment created

REM Step 4: Install backend dependencies
echo [INFO] Installing backend dependencies...
python -m pip install --upgrade pip
pip install -r requirements.txt
echo [SUCCESS] Backend dependencies installed

REM Step 5: Check .env file
echo [INFO] Checking .env file...
if not exist ".env" (
    echo [WARNING] .env file not found. Creating from template...
    copy .env.example .env
    echo [WARNING] Please edit backend\.env and add your GOOGLE_API_KEY
)

REM Step 6: Setup database
echo [INFO] Setting up database...
python -c "from app.core.database.setup_database import setup_database; setup_database()"
echo [SUCCESS] Database setup complete

REM Step 7: Seed agent memory
echo [INFO] Seeding agent memory...
python app\core\seeds\seed_memory.py
echo [SUCCESS] Agent memory seeded

REM Step 8: Install frontend dependencies
echo [INFO] Installing frontend dependencies...
cd ..\frontend
call npm install
echo [SUCCESS] Frontend dependencies installed

REM Step 9: Create frontend .env
echo [INFO] Creating frontend .env file...
if not exist ".env" (
    echo VITE_API_URL=http://localhost:8000 > .env
    echo VITE_API_VERSION=v1 >> .env
    echo VITE_APP_NAME=NL2SQL AI Assistant >> .env
    echo VITE_APP_VERSION=1.0.0 >> .env
    echo [SUCCESS] Frontend .env file created
)

cd ..

echo.
echo ==========================================
echo Setup Complete! 🎉
echo ==========================================
echo.
echo Next steps:
echo 1. Edit backend\.env and add your GOOGLE_API_KEY
echo 2. Run scripts\start_backend.bat to start backend
echo 3. Run scripts\start_frontend.bat to start frontend
echo.
pause