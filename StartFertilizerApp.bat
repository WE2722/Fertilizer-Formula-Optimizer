@echo off
REM Activate the virtual environment and run the Streamlit app
cd /d %~dp0

REM Optional: Activate venv if needed (uncomment if you want to activate)
REM call .venv\Scripts\activate

REM Run the app using the venv's Python
.venv\Scripts\python.exe -m streamlit run app.py

pause
