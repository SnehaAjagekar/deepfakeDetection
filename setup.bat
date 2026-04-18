@echo off
REM Quick Start Script for Deepfake Detection App (Windows)

echo ==================================================
echo 🚀 Deepfake Detection - Quick Start
echo ==================================================
echo.

REM Check Python
echo Checking Python...
python --version >nul 2>&1
if %errorlevel% neq 0 (
    echo ⚠ Python 3 not found. Please install Python 3.8+
    exit /b 1
)
echo ✓ Python found:
python --version

REM Check Node
echo.
echo Checking Node.js...
node --version >nul 2>&1
if %errorlevel% neq 0 (
    echo ⚠ Node.js not found. Please install Node.js 16+
    exit /b 1
)
echo ✓ Node.js found:
node --version

REM Setup Backend
echo.
echo Setting up Backend...
cd backend

if not exist "venv" (
    echo Creating virtual environment...
    python -m venv venv
)

echo Activating virtual environment...
call venv\Scripts\activate.bat

echo Installing Python dependencies...
pip install -r requirements.txt

echo ✓ Backend setup complete

REM Setup Frontend
echo.
echo Setting up Frontend...
cd ..\frontend

echo Installing Node dependencies...
call npm install

echo ✓ Frontend setup complete

REM Instructions
echo.
echo ==================================================
echo ✓ Setup Complete!
echo ==================================================
echo.
echo To start the application:
echo.
echo Terminal 1 - Backend:
echo   cd backend
echo   venv\Scripts\activate
echo   python app.py
echo.
echo Terminal 2 - Frontend:
echo   cd frontend
echo   npm run dev
echo.
echo Then open: http://localhost:5173
echo.
echo ==================================================
