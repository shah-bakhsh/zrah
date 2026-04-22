@echo off
echo ============================================
echo   Zrah | Advanced Phishing Detection
echo ============================================
echo.

echo [1/2] Starting Zrah API Engine on port 8001...
start "Zrah API" cmd /k "cd /d %~dp0 && python app.py"

echo [2/2] Starting Zrah Dashboard on port 8501...
timeout /t 2 /nobreak >nul
start "Zrah Dashboard" cmd /k "cd /d %~dp0 && streamlit run dashboard.py --server.port 8501"

echo.
echo ============================================
echo   Zrah Services Online!
echo   API:       http://localhost:8001
echo   API Docs:  http://localhost:8001/docs
echo   Dashboard: http://localhost:8501
echo ============================================
echo.
echo Close this window or press Ctrl+C to stop.
pause
