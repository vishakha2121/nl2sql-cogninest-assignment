@echo off
REM =====================================================
REM Start Frontend Server Script - Windows
REM =====================================================

title NL2SQL Frontend Server
echo 🎨 Starting NL2SQL Frontend Server
echo ==================================
echo.

REM Check if node_modules exists
if not exist "frontend\node_modules" (
    echo [ERROR] Node modules not found. Please run setup.bat first
    pause
    exit /b 1
)

REM Navigate to frontend
cd frontend

REM Check .env file
if not exist ".env" (
    echo [INFO] Creating .env file...
    echo VITE_API_URL=http://localhost:8000 > .env
    echo VITE_API_VERSION=v1 >> .env
    echo VITE_APP_NAME=NL2SQL AI Assistant >> .env
    echo VITE_APP_VERSION=1.0.0 >> .env
    echo [SUCCESS] .env file created
)

echo.
echo [SUCCESS] Starting Vite dev server on http://localhost:5173
echo.
echo Press Ctrl+C to stop the server
echo.

REM Start dev server
call npm run dev

pause