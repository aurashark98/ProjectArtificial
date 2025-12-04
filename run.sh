#!/bin/bash

# Startup Script untuk Deteksi Emosi - SMK Telkom Sidoarjo
# Script ini akan mengatur environment dan menjalankan aplikasi

echo ""
echo "========================================"
echo "Deteksi Emosi - SMK Telkom Sidoarjo"
echo "========================================"
echo ""

# Check if Python is installed
if ! command -v python3 &> /dev/null; then
    echo "[ERROR] Python3 tidak terinstall"
    echo "Silakan install Python dari https://www.python.org/"
    exit 1
fi

echo "[OK] Python ditemukan"
python3 --version

# Check if virtual environment exists
if [ ! -d "venv" ]; then
    echo ""
    echo "[INFO] Membuat virtual environment..."
    python3 -m venv venv
    echo "[OK] Virtual environment berhasil dibuat"
fi

# Activate virtual environment
echo ""
echo "[INFO] Mengaktifkan virtual environment..."
source venv/bin/activate

# Install requirements
echo ""
echo "[INFO] Menginstall dependencies..."
pip install -q -r requirements.txt
echo "[OK] Dependencies berhasil diinstall"

# Run the application
echo ""
echo "========================================"
echo "Aplikasi siap dijalankan!"
echo "========================================"
echo ""
echo "URL: http://localhost:5000"
echo ""
echo "Tekan CTRL+C untuk menghentikan aplikasi"
echo ""

read -p "Tekan Enter untuk melanjutkan..."

echo "[INFO] Menjalankan aplikasi..."
python backend/app.py
