@echo off
echo ========================================
echo   AI-Powered Sales Report Generator
echo   Lenskart Intelligence Dashboard
echo ========================================
echo.

REM Check if data exists, if not generate it
if not exist "data\sales_data.csv" (
    echo [1/2] Generating sample sales data...
    python data_generator.py
    echo.
) else (
    echo [1/2] Data already exists, skipping generation...
    echo.
)

echo [2/2] Launching Streamlit application...
echo.
echo Opening dashboard in your browser...
echo Press Ctrl+C to stop the server
echo.

REM Launch Streamlit app
streamlit run app.py

pause
