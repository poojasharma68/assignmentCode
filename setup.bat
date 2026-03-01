@echo off
echo ========================================
echo   Pipeline Builder - Complete Setup
echo ========================================
echo.

echo This will install all dependencies for both frontend and backend.
echo.
pause

echo [1/2] Installing Frontend Dependencies (npm)...
cd frontend
call npm install
if errorlevel 1 (
    echo.
    echo ERROR: Failed to install frontend dependencies.
    echo Make sure Node.js is installed.
    pause
    exit /b 1
)
echo Frontend dependencies installed successfully!
echo.

echo [2/2] Installing Backend Dependencies (pip)...
cd ..\backend
python -m pip install -r requirements.txt
if errorlevel 1 (
    echo.
    echo ERROR: Failed to install backend dependencies.
    echo Make sure Python is installed and pip is available.
    pause
    exit /b 1
)
echo Backend dependencies installed successfully!
echo.

echo ========================================
echo   Setup Complete!
echo ========================================
echo.
echo To start the application, run: start.bat
echo Or from frontend folder: npm run start:all
echo.
pause
