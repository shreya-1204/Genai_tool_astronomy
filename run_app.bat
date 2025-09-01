@echo off
echo Starting Generative AI Astronomy Sky Simulation...
echo.
cd /d "%~dp0"
"%~dp0.venv\Scripts\python.exe" app.py
pause
