@echo off
echo ========================================
echo Testing GPU Configuration
echo ========================================
echo.
call conda activate openfront
python test_gpu.py
pause
