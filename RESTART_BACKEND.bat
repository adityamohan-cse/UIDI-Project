@echo off
ECHO.
ECHO ============================================================
ECHO   Restarting Backend Server with Real Data Support
ECHO ============================================================
ECHO.

cd /d "%~dp0backend"

ECHO Stopping any existing Python processes...
taskkill /F /IM python.exe 2>nul
timeout /t 2 /nobreak >nul

ECHO.
ECHO Starting backend server...
ECHO Backend will run on: http://localhost:5000
ECHO.
ECHO Press CTRL+C to stop the server
ECHO.

python app.py

pause
