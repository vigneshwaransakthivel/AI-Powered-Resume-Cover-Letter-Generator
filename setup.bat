@echo off
REM Setup script for AI Resume & Cover Letter Generator

echo.
echo ====================================
echo AI Resume & Cover Letter Generator
echo Setup Script
echo ====================================
echo.

REM Create virtual environment if it doesn't exist
if not exist .venv (
    echo Creating virtual environment...
    python -m venv .venv
    echo Virtual environment created.
) else (
    echo Virtual environment already exists.
)

echo.
echo Activating virtual environment...
call .venv\Scripts\activate.bat

echo.
echo Installing dependencies from requirements.txt...
pip install -r requirements.txt

echo.
echo ====================================
echo Setup complete!
echo ====================================
echo.
echo To run the application:
echo   streamlit run app.py
echo.
pause
