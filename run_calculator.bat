@echo off
echo Starting Sports Betting Calculator...

py --version >nul 2>&1
if %errorlevel% neq 0 (
    echo Python was not found on your system.
    echo Please install Python 3.6 or higher from https://www.python.org/downloads/
    echo Make sure to check "Add Python to PATH" during installation.
    echo.
    echo Press any key to exit...
    pause >nul
    exit /b
)

py betting_calculator_gui.py
if %errorlevel% neq 0 (
    echo.
    echo An error occurred while running the application.
    echo Please make sure Python and Tkinter are properly installed.
)

pause