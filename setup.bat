@echo off
echo Simple Google Form Monitor Setup
echo ==================================

echo.
echo 1. Installing Python dependencies...
pip install -r requirements.txt

echo.
echo 2. Configuration already set up in .env
echo.
echo 3. Testing setup...
python simple_monitor.py --test

echo.
echo ✅ Setup complete!
echo.
echo Your monitor is ready! Commands:
echo • Test:  python simple_monitor.py --test
echo • Start: python simple_monitor.py
echo • Check once: python simple_monitor.py --check-once
echo.
pause
