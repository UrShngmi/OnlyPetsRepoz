@echo off
echo ========================================
echo   OnlyPets - Pet Adoption Application
echo ========================================
echo.
echo Starting application...
echo.
python main.py
if errorlevel 1 (
    echo.
    echo ERROR: Application failed to start
    echo Please check that Python and dependencies are installed
    echo.
    pause
)
