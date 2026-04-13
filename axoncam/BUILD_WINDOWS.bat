@echo off
:: AxonCam Build Script
:: Run this on Windows to produce AxonCam.exe in the dist/ folder

echo ============================================
echo  AxonCam - Build Script
echo ============================================
echo.

:: Check Python
python --version >nul 2>&1
if errorlevel 1 (
    echo [ERROR] Python not found. Install Python 3.10+ from python.org
    pause
    exit /b 1
)

:: Install dependencies
echo [1/3] Installing dependencies...
pip install pillow opencv-python-headless numpy keyboard pynput mss pyinstaller pystray --quiet
if errorlevel 1 (
    echo [ERROR] Failed to install dependencies
    pause
    exit /b 1
)

:: Build
echo [2/3] Building AxonCam.exe...
cd /d "%~dp0src"
pyinstaller AxonCam.spec --clean --noconfirm

if errorlevel 1 (
    echo [ERROR] Build failed. See output above.
    pause
    exit /b 1
)

:: Move output
echo [3/3] Done!
echo.
echo AxonCam.exe is in:
echo   %~dp0src\dist\AxonCam.exe
echo.
echo Share that single .exe file with anyone.
echo.
pause
