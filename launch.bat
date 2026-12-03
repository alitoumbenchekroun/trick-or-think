@echo off
echo Installing dependencies...
py -m pip install -r requirements.txt --quiet
echo.
echo Starting Trick or Think...
py main.py
pause
