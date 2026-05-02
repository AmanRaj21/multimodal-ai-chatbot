@echo off
title Billie Auto Setup
cd /d %~dp0

echo ==================================
echo        BILLIE AUTO INSTALLER
echo ==================================
echo.

python --version >nul 2>&1
if errorlevel 1 (
    echo Python is not installed.
    echo Please install Python 3.10+ first.
    pause
    exit
)

echo Upgrading pip...
python -m pip install --upgrade pip

echo Installing required packages...
pip install ^
AppOpener ^
pywhatkit ^
python-dotenv ^
beautifulsoup4 ^
rich ^
groq ^
requests ^
keyboard ^
googlesearch-python ^
SpeechRecognition ^
pygame ^
edge-tts ^
pyttsx3

echo Starting Billie...
python Main.py

pause