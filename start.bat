@echo off
call "D:\Anaconda\Scripts\activate.bat" "D:\Anaconda"
cd /d "%~dp0"
start "" /b cmd /c "timeout /t 3 >nul && start http://127.0.0.1:8000"
python -m uvicorn web:app
pause