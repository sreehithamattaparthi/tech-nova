@echo off
REM Start PulseGuard AI Application

cd /d "%~dp0"

echo.
echo ========================================
echo   Starting PulseGuard AI...
echo ========================================
echo.

REM Check if virtual environment exists
if not exist "venv\Scripts\activate.bat" (
    echo ERROR: Virtual environment not found!
    echo Please run install.bat first.
    pause
    exit /b 1
)

REM Activate virtual environment
call venv\Scripts\activate.bat

REM Start the application
echo Starting Flask application...
python run.py

pause
