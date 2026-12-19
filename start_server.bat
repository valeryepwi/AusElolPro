@echo off
cd /d "%~dp0"
for /f "tokens=5" %%a in ('netstat -aon ^| findstr ":8050 " ^| findstr "LISTENING"') do (
    echo Stopping previous server PID %%a...
    taskkill /F /PID %%a >nul 2>&1
)
echo Starting AusEvol Pro Web Server on http://127.0.0.1:8050 ...
start "" http://127.0.0.1:8050
C:\Users\Professional\AppData\Local\Programs\Python\Python312\python.exe server.py
pause
