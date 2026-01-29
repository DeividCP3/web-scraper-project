@echo off
echo ===================================
echo Installing dependencies...
echo ===================================
pip install -r requirements.txt

echo.
echo ===================================
echo Running the scraper...
echo ===================================
python scraper.py

echo.
echo ===================================
echo Done! Check the CSV and JSON files
echo ===================================
pause



