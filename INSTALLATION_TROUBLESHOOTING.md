# 🔧 INSTALLATION & TROUBLESHOOTING GUIDE

Panduan lengkap untuk mengatasi masalah instalasi dan running aplikasi.

---

## 📋 Pre-Installation Checklist

- [ ] Python 3.8+ sudah terinstall
- [ ] pip sudah tersedia
- [ ] Kamera terhubung dengan baik
- [ ] Browser modern (Chrome/Firefox/Edge)
- [ ] RAM minimal 4GB
- [ ] Internet connection (untuk download dependencies)

---

## ⚙️ Instalasi Step by Step

### Step 1: Install Python

**Windows:**
1. Download dari: https://www.python.org/downloads/
2. Jalankan installer
3. **PENTING:** Check "Add Python to PATH"
4. Finish

**Verifikasi:**
```cmd
python --version
pip --version
```

**Linux:**
```bash
sudo apt-get update
sudo apt-get install python3 python3-pip
```

**Mac:**
```bash
brew install python3
```

### Step 2: Download/Clone Project

Pastikan Anda sudah memiliki folder `deteksi_emosi` dengan struktur yang benar.

```bash
cd deteksi_emosi
```

### Step 3: Create Virtual Environment

**Windows:**
```cmd
python -m venv venv
venv\Scripts\activate
```

**Linux/Mac:**
```bash
python3 -m venv venv
source venv/bin/activate
```

**Verifikasi:** Prompt harus menunjukkan `(venv)` di depan.

### Step 4: Upgrade pip

```bash
python -m pip install --upgrade pip
```

### Step 5: Install Dependencies

```bash
pip install -r requirements.txt
```

**Ini akan memerlukan waktu 5-15 menit tergantung kecepatan internet.**

---

## ❌ Common Installation Problems

### Problem 1: "python: command not found"

**Penyebab:**
- Python tidak terinstall
- Python tidak ada di PATH

**Solusi:**
```bash
# Windows: Install Python dari https://www.python.org/

# Linux/Mac: 
brew install python3
# atau
sudo apt-get install python3

# Verifikasi:
python --version
# atau
python3 --version
```

### Problem 2: "No module named 'venv'"

**Penyebab:**
- Python versi lama atau tidak lengkap

**Solusi:**
```bash
# Linux/Mac
sudo apt-get install python3-venv

# Windows - Reinstall Python dengan membuat virtual environment included
```

### Problem 3: "pip: command not found"

**Penyebab:**
- pip tidak terinstall

**Solusi:**
```bash
python -m pip install --upgrade pip
```

### Problem 4: "ModuleNotFoundError: No module named 'deepface'"

**Penyebab:**
- Instalasi dependencies tidak lengkap
- Virtual environment tidak activate

**Solusi:**
```bash
# Pastikan virtual environment aktif:
# Windows:
venv\Scripts\activate

# Linux/Mac:
source venv/bin/activate

# Install lagi:
pip install -r requirements.txt

# Atau install specific module:
pip install deepface
```

### Problem 5: "Permission denied" (Linux/Mac)

**Penyebab:**
- Script tidak executable

**Solusi:**
```bash
chmod +x run.sh
./run.sh
```

### Problem 6: Instalasi dependencies sangat lambat

**Penyebab:**
- DeepFace dan dependencies besar perlu download models

**Solusi:**
```bash
# Gunakan pip cache:
pip install --cache-dir ~/.pip -r requirements.txt

# Atau install dependencies satu per satu:
pip install Flask==2.3.0
pip install Flask-CORS==4.0.0
pip install opencv-python==4.7.0
pip install numpy==1.24.3
pip install deepface==0.0.67
```

---

## 🎯 Running Application Issues

### Problem 1: "Port 5000 already in use"

**Penyebab:**
- Port 5000 sedang digunakan aplikasi lain

**Solusi:**
```bash
# Windows - Find process using port:
netstat -ano | findstr :5000

# Lihat hasil, kemudian:
taskkill /PID <PID> /F

# Atau ubah port di app.py:
# Ubah: app.run(debug=True, host='0.0.0.0', port=5000)
# Menjadi: app.run(debug=True, host='0.0.0.0', port=5001)
```

**Linux/Mac:**
```bash
lsof -i :5000
kill -9 <PID>
```

### Problem 2: "Cannot find camera"

**Penyebab:**
- Camera tidak terkoneksi
- Camera digunakan aplikasi lain
- Permission ditolak

**Solusi:**
1. **Verifikasi camera terkoneksi:**
   - Windows: Settings > Devices > Cameras
   - Linux: `ls /dev/video*`
   - Mac: System Preferences > Security & Privacy > Camera

2. **Give browser permission:**
   - Chrome: Settings > Privacy > Site Settings > Camera
   - Firefox: Preferences > Privacy > Permissions > Camera

3. **Close other apps using camera:**
   - Close Zoom, Skype, OBS, dll

4. **Test camera:**
   ```python
   import cv2
   cap = cv2.VideoCapture(0)
   ret, frame = cap.read()
   print("Camera OK" if ret else "Camera ERROR")
   cap.release()
   ```

### Problem 3: "Cannot access http://localhost:5000"

**Penyebab:**
- Server tidak running
- Port salah
- Firewall blocking

**Solusi:**
```bash
# Pastikan server running:
python backend/app.py

# Output harus menunjukkan:
# * Running on http://127.0.0.1:5000

# Buka browser dengan URL yang benar:
http://localhost:5000

# Jika using port berbeda:
http://localhost:PORT
```

### Problem 4: "ModuleNotFoundError" saat menjalankan app

**Penyebab:**
- Virtual environment tidak activated
- Dependencies tidak terinstall

**Solusi:**
```bash
# Activate venv:
# Windows:
venv\Scripts\activate

# Linux/Mac:
source venv/bin/activate

# Install dependencies:
pip install -r requirements.txt

# Run app:
python backend/app.py
```

---

## 🎥 Camera Access Problems

### Windows

**Grant Camera Permission:**
1. Settings > Privacy & Security > Camera
2. Turn on "Camera access"
3. Ensure "Allow apps to access your camera" is ON
4. Add browser to allowed apps

**If still not working:**
```cmd
# Reinstall camera driver
# Device Manager > Cameras > Right-click > Update driver
```

### Mac

**Grant Camera Permission:**
1. System Preferences > Security & Privacy > Camera
2. Add browser to list
3. Restart browser

**Check camera:**
```bash
ls -la /dev/video*
```

### Linux

**Install camera support:**
```bash
sudo apt-get install cheese  # Camera test app
sudo usermod -a -G video $USER
```

**Verify camera:**
```bash
v4l2-ctl --list-devices
cheese  # Launch camera test
```

---

## 💻 System Requirements Verification

### Check Python Version
```bash
python --version
# Should be 3.8 or higher
```

### Check Available RAM
```bash
# Windows:
wmic OS get TotalVisibleMemorySize

# Linux:
free -h

# Mac:
system_profiler SPHardwareDataType
```

### Check Disk Space
```bash
# Windows:
dir C:

# Linux/Mac:
df -h
```

### Minimum Requirements
- **Python:** 3.8+
- **RAM:** 4GB
- **Disk:** 2GB (untuk dependencies)
- **Camera:** HD quality preferred

---

## 📦 Dependency Issues

### If pip install fails:

```bash
# Update pip first:
python -m pip install --upgrade pip

# Try installing with --no-cache-dir:
pip install --no-cache-dir -r requirements.txt

# Install dependencies individually:
pip install Flask
pip install Flask-CORS
pip install opencv-python
pip install numpy
pip install deepface

# If specific package fails:
pip install <package_name> --upgrade
```

### OpenCV installation issues (Windows):

```bash
# Sometimes opencv requires Visual C++ redistributables
# Download from: https://support.microsoft.com/en-us/help/2977003/

# Or try pre-built wheel:
pip install opencv-python-headless
```

### DeepFace issues:

```bash
# DeepFace requires TensorFlow (large download)
# Make sure you have good internet connection

# Or try installing dependencies separately:
pip install tensorflow
pip install keras
pip install tf-keras
pip install pillow
pip install scikit-learn
pip install deepface
```

---

## 🧪 Testing Installation

### Test Python & Virtual Environment
```bash
python --version
pip --version
pip list  # Should show installed packages
```

### Test Required Modules
```python
import flask
import cv2
import numpy
import deepface
print("All imports successful!")
```

### Test Camera Access
```python
import cv2
cap = cv2.VideoCapture(0)
if cap.isOpened():
    print("Camera accessible")
    cap.release()
else:
    print("Camera not accessible")
```

### Full System Test
```bash
python test_utils.py
# Should run all tests without errors
```

---

## 📝 Log Files

Application logs disimpan di folder `logs/`:

```bash
# View logs:
# Windows:
type logs\emotion_detection_*.log

# Linux/Mac:
tail -f logs/emotion_detection_*.log
```

**Untuk troubleshooting, share log file dengan support.**

---

## 🆘 Getting Help

Jika masalah masih berlanjut:

1. **Check logs:**
   ```bash
   type logs/emotion_detection_*.log
   ```

2. **Collect info:**
   - Python version: `python --version`
   - Installed packages: `pip list`
   - OS version
   - Error message lengkap

3. **Contact support:**
   - Email: support@smktelkomsidoarjo.sch.id
   - Include collected info dan log file

---

## ✅ Installation Complete Checklist

- [ ] Python 3.8+ installed
- [ ] Virtual environment created
- [ ] Dependencies installed successfully
- [ ] Application runs without errors
- [ ] Browser can access http://localhost:5000
- [ ] Camera permission granted
- [ ] Camera working in application

If all checked, you're ready to use the Emotion Detection System! 🎉

---

**Updated: November 2024**
