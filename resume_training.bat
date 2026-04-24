@echo off
echo ========================================
echo OpenFront AI - Resume Training
echo ========================================
echo.
echo Resuming from latest checkpoint...
echo.
call conda activate openfront
python main.py --mode resume --online
pause
