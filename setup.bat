@echo off
setlocal enabledelayedexpansion

echo ========================================
echo Quick Action Launcher - Setup
echo ========================================
echo.

REM Get the directory where this script is located
cd /d "%~dp0"

REM Check if Python is available
python --version >nul 2>&1
if errorlevel 1 (
    echo [ERROR] Python is not installed or not in PATH
    echo Please install Python 3.7 or higher
    echo Download from: https://www.python.org/downloads/
    pause
    exit /b 1
)

echo [1/4] Checking Python installation...
python --version
echo.

REM Check if virtual environment already exists
if exist "venv\" (
    echo [2/4] Virtual environment already exists
    echo.
    choice /C YN /M "Do you want to recreate it"
    if errorlevel 2 (
        echo Skipping venv creation...
        goto :install
    )
    echo Removing old virtual environment...
    rmdir /s /q venv
)

echo [2/4] Creating virtual environment...
python -m venv venv
if errorlevel 1 (
    echo [ERROR] Failed to create virtual environment
    pause
    exit /b 1
)
echo Virtual environment created successfully
echo.

:install
echo [3/4] Activating virtual environment...
call venv\Scripts\activate.bat
if errorlevel 1 (
    echo [ERROR] Failed to activate virtual environment
    pause
    exit /b 1
)
echo.

echo [4/4] Installing dependencies...
echo.
python -m pip install --upgrade pip
pip install -r requirements.txt
if errorlevel 1 (
    echo [ERROR] Failed to install dependencies
    pause
    exit /b 1
)
echo.

echo ========================================
echo Setup completed successfully!
echo ========================================
echo.
echo Next steps:
echo   1. Run 'runner.bat' to start the launcher
echo   2. Or manually run: venv\Scripts\activate.bat
echo                       python -m quick_launcher.main
echo.
pause
