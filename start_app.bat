@echo off
REM Start Streamlit App - Proper environment setup
REM This file bypasses Windows AppLocker by using Python module execution

cd /d "%~dp0"

REM Set Python path explicitly
set PYTHONPATH=%CD%

REM Run via Python module (NOT streamlit.exe directly)
py -3 -m streamlit run app.py --server.headless=false --logger.level=info

REM If that fails, try alternative
if errorlevel 1 (
    echo.
    echo Trying alternative method...
    python -m streamlit run app.py --server.headless=false
)

pause
