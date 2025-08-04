@echo off

REM Run the Advanced AI Language Model

echo Starting Advanced AI Language Model...
echo ======================================

REM Check if Python is installed
python --version >nul 2>&1
if %errorlevel% neq 0 (
    echo Python is not installed. Please install Python to run this AI system.
    pause
    exit /b 1
)

REM Check if required modules exist
if not exist "ai_core" (
    echo AI core modules not found. Please ensure all AI modules are in the 'ai_core' directory.
    pause
    exit /b 1
)

REM Run the main AI system
echo AI System is starting...
echo Type 'quit' or 'exit' to stop the AI system.
echo.
python main.py

pause
