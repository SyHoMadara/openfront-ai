@echo off
echo ========================================
echo OpenFront AI - Simulation Training
echo ========================================
echo.
echo This mode trains locally without server
echo Fast but uses simplified game logic
echo.
call conda activate openfront
python main.py --mode train
pause
