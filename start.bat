@echo off
echo ========================================
echo Starting Aadhaar Analytics Dashboard
echo ========================================
echo.

REM Change to the directory where this script is located
cd /d "%~dp0"

echo Starting Backend Server...
cd backend
start cmd /k "venv\Scripts\activate && python app.py"
echo.
echo Waiting 3 seconds for backend to start...
timeout /t 3 /nobreak > nul
echo.
echo Starting Frontend Server...
cd ..\frontend
start cmd /k "npm run dev"
echo.
echo ========================================
echo Application Starting!
echo ========================================
echo.
echo Backend: http://localhost:5000
echo Frontend: http://localhost:3000
echo.
echo Two terminal windows will open.
echo Close this window when done.
echo.
pause
