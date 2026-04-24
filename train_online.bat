@echo off
echo ========================================
echo OpenFront AI - Online Training
echo ========================================
echo.
echo Make sure OpenFront server is running!
echo Server should be at: http://localhost:8080
echo.
echo To start server:
echo   cd OpenFrontIO
echo   npm run dev
echo.
pause
call conda activate openfront
python main.py --mode train --online
pause
