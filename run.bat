@echo off
REM Startup Script untuk Deteksi Emosi - SMK Telkom Sidoarjo
REM Script ini akan mengatur environment dan menjalankan aplikasi

echo.
echo ========================================
echo Deteksi Emosi - SMK Telkom Sidoarjo
echo ========================================
echo.

REM Check if Python is installed
python --version >nul 2>&1
if errorlevel 1 (
    echo [ERROR] Python tidak terinstall atau tidak ada di PATH
    echo Silakan install Python dari https://www.python.org/
    pause
    exit /b 1
)

echo [OK] Python ditemukan
python --version

REM Check if virtual environment exists
if not exist "venv\" (
    echo.
    echo [INFO] Membuat virtual environment...
    python -m venv venv
    echo [OK] Virtual environment berhasil dibuat
)

REM Activate virtual environment
echo.
echo [INFO] Mengaktifkan virtual environment...
call venv\Scripts\activate.bat

REM Install requirements
echo.
echo [INFO] Menginstall dependencies...
pip install -q -r requirements.txt
echo [OK] Dependencies berhasil diinstall

REM Run the application
echo.
echo ========================================
echo Aplikasi siap dijalankan!
echo ========================================
echo.
echo URL: http://localhost:5000
echo.
echo Tekan CTRL+C untuk menghentikan aplikasi
echo.
pause

echo [INFO] Menjalankan aplikasi...
python backend/app.py

pause
