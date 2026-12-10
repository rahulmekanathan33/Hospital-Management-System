@echo off
cd /d "%~dp0"

echo Starting Hospital API...
start "Hospital API" cmd /k "python api.py"

timeout /t 3 /nobreak >nul

echo Starting Hospital Website...
start "Hospital Website" cmd /k "python app.py"

timeout /t 5 /nobreak >nul

start http://127.0.0.1:5000

pause