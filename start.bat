@echo off
echo ========================================
echo   Pipeline Builder - Setup and Start
echo ========================================
echo.

echo [1/3] Installing Frontend Dependencies...
cd frontend
if not exist node_modules (
    echo Installing npm packages...
    call npm install
) else (
    echo Frontend dependencies already installed.
)
echo.

echo [2/3] Installing Backend Dependencies...
cd ..\backend
python -m pip install -q -r requirements.txt
if errorlevel 1 (
    echo.
    echo ERROR: Failed to install backend dependencies.
    echo Make sure Python is installed and pip is available.
    pause
    exit /b 1
)
echo Backend dependencies installed.
echo.

echo [3/3] Starting Both Servers...
echo.
echo Backend will run on: http://localhost:8000
echo Frontend will run on: http://localhost:3000
echo.
echo Press Ctrl+C to stop both servers
echo.
cd ..\frontend
call npm run start:all
