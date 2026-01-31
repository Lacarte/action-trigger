@echo off
setlocal enabledelayedexpansion

REM Get the directory where this script is located
cd /d "%~dp0"

REM Check if virtual environment exists
if not exist "venv\" (
    echo ========================================
    echo Virtual environment not found!
    echo ========================================
    echo.
    echo Please run 'setup.bat' first to set up the environment.
    echo.
    pause
    exit /b 1
)

REM Activate virtual environment
call venv\Scripts\activate.bat
if errorlevel 1 (
    echo [ERROR] Failed to activate virtual environment
    pause
    exit /b 1
)

REM Check if required packages are installed
python -c "import pynput, pystray, PIL" >nul 2>&1
if errorlevel 1 (
    echo ========================================
    echo Dependencies not installed!
    echo ========================================
    echo.
    echo Please run 'setup.bat' first to install dependencies.
    echo.
    pause
    exit /b 1
)

REM Clear screen and run the launcher
cls
echo ========================================
echo Quick Action Launcher
echo ========================================
echo.
echo Starting launcher...
echo.
echo Instructions:
echo   - Press Left Ctrl 4 times (within 0.8s gaps)
echo   - Watch the system tray icon for visual feedback
echo   - Action menu will appear after 4th press
echo   - Press A or B to execute actions
echo   - Press ESC to cancel
echo.
echo Press Ctrl+C to exit the launcher
echo ========================================
echo.

REM Run the launcher
python -m quick_launcher.main

REM If the launcher exits, pause so user can see any error messages
if errorlevel 1 (
    echo.
    echo ========================================
    echo Launcher exited with error
    echo ========================================
    pause
)
