@echo off
echo ========================================
echo Aadhaar Analytics Dashboard - Setup
echo ========================================
echo.

REM Change to the directory where this script is located
cd /d "%~dp0"

echo [1/4] Setting up Python Backend...
cd backend
python -m venv venv
call venv\Scripts\activate
pip install -r requirements.txt
echo Backend dependencies installed!
echo.

echo [2/4] Setting up React Frontend...
cd ..\frontend
call npm install
echo Frontend dependencies installed!
echo.

echo ========================================
echo Setup Complete!
echo ========================================
echo.
echo To run the application:
echo.
echo 1. Start Backend (in one terminal):
echo    cd backend
echo    venv\Scripts\activate
echo    python app.py
echo.
echo 2. Start Frontend (in another terminal):
echo    cd frontend
echo    npm run dev
echo.
echo 3. Open http://localhost:3000 in your browser
echo.
pause
