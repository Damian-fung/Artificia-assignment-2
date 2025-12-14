@echo off
REM Windows batch file to run the stats dashboard server
REM Usage: Double-click this file to start the server

cd /d "%~dp0"

echo Starting Image Dataset Stats Dashboard...
echo.
echo Generating image list...
python generate_image_list.py

echo.
echo Starting HTTP server...
echo.
echo Opening browser at http://localhost:8000/stats.html
echo.
echo Press Ctrl+C to stop the server
echo.

python serve.py

pause
