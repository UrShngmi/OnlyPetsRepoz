@echo off
cls
echo ========================================
echo   OnlyPets - Pet Adoption Application
echo ========================================
echo.
echo Starting application...
echo.
echo Admin Credentials:
echo   Email: admin@onlypets.com
echo   Password: admin123
echo.
echo ========================================
echo.

REM Use the Microsoft Store Python
C:\Users\Xzilleon2\AppData\Local\Microsoft\WindowsApps\python.exe main.py

if errorlevel 1 (
    echo.
    echo ========================================
    echo ERROR: Application failed to start
    echo ========================================
    echo.
    pause
)
