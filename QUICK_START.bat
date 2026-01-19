@echo off
REM Quick Start Script for Aadhaar Analytics Dashboard
REM This script starts both backend and frontend servers

echo ========================================
echo Aadhaar Analytics Dashboard - Quick Start
echo ========================================
echo.

REM Check if Python is available
python --version >nul 2>&1
if errorlevel 1 (
    echo [ERROR] Python not found! Please install Python 3.8+
    pause
    exit /b 1
)

REM Check if Node.js is available
node --version >nul 2>&1
if errorlevel 1 (
    echo [ERROR] Node.js not found! Please install Node.js
    pause
    exit /b 1
)

echo [1/4] Checking backend dependencies...
cd /d "%~dp0backend"
python -c "import flask" >nul 2>&1
if errorlevel 1 (
    echo Backend dependencies missing. Installing...
    pip install -r requirements.txt
)

echo [2/4] Checking frontend dependencies...
cd /d "%~dp0frontend"
if not exist "node_modules\" (
    echo Frontend dependencies missing. Installing...
    echo This may take a few minutes...
    call npm install
)

echo.
echo [3/4] Starting Backend Server...
echo.
start "Aadhaar Backend" cmd /k "cd /d "%~dp0backend" && python app.py"
timeout /t 3 /nobreak >nul

echo [4/4] Starting Frontend Server...
echo.
start "Aadhaar Frontend" cmd /k "cd /d "%~dp0frontend" && npm run dev"

echo.
echo ========================================
echo   Servers Starting!
echo ========================================
echo.
echo Backend:  http://localhost:5000
echo Frontend: http://localhost:3000 (or check the terminal)
echo.
echo Two terminal windows have opened:
echo   1. Backend (Flask) - Keep this running
echo   2. Frontend (React) - Keep this running
echo.
echo Open your browser and navigate to the frontend URL
echo shown in the Frontend terminal window.
echo.
echo Press Ctrl+C in each terminal to stop the servers.
echo ========================================
echo.

REM Open browser after a delay
timeout /t 10 /nobreak >nul
start http://localhost:3000

echo.
echo Quick Start script completed!
echo.
pause
