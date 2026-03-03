@echo off
echo ========================================
echo Starting Deep Learning Recommendation System
echo ========================================
echo.

echo [1/2] Starting Backend API Server...
start "Backend API" cmd /c "cd backend && py -m uvicorn main:app --host 0.0.0.0 --port 8000"
timeout /t 3 /nobreak > nul

echo [2/2] Starting Frontend Web Server...
start "Frontend Web" cmd /c "cd frontend && py -m http.server 3000"
timeout /t 2 /nobreak > nul

echo.
echo ========================================
echo ✅ System Started Successfully!
echo ========================================
echo.
echo Backend API:  http://localhost:8000
echo API Docs:     http://localhost:8000/docs
echo Frontend Web: http://localhost:3000
echo.
echo Press any key to open web browser...
pause > nul

start http://localhost:3000

echo.
echo System is running!
echo Close this window to stop all servers.
echo ========================================
pause
