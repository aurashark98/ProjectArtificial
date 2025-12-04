⚠️ INSTALASI PYTHON 3.13.5 - PANDUAN KHUSUS
================================================

Jika Anda menggunakan Python 3.13.5, ada beberapa langkah khusus yang perlu diikuti karena beberapa package belum sepenuhnya support Python 3.13.

SOLUSI QUICK FIX:
================================================

Opsi 1: Downgrade Python ke 3.12 (RECOMMENDED - PALING MUDAH)
-----------------------------------------------------------
1. Uninstall Python 3.13.5
   - Settings > Add or remove programs
   - Find Python 3.13
   - Click Uninstall

2. Install Python 3.12
   - Download dari: https://www.python.org/downloads/
   - Jalankan installer
   - PENTING: Check "Add Python to PATH"

3. Delete venv lama:
   - Delete folder: deteksi_emosi/venv

4. Buat virtual environment baru:
   - python -m venv venv
   - venv\Scripts\activate
   - pip install -r requirements.txt

5. Jalankan aplikasi:
   - python backend/app.py


Opsi 2: Install Package Satu Per Satu (Untuk Python 3.13)
----------------------------------------------------------
Jika ingin tetap gunakan Python 3.13, ikuti langkah ini:

1. Activate venv:
   venv\Scripts\activate

2. Install Flask:
   pip install Flask==3.0.0 Flask-CORS==4.0.0

3. Install OpenCV:
   pip install opencv-python

4. Install NumPy:
   pip install numpy

5. Install DeepFace (ini akan download TensorFlow auto):
   pip install deepface

6. Wait untuk semua download selesai (bisa 30 menit+)

7. Jalankan app:
   python backend/app.py


Opsi 3: Manual Install Dependencies (Advanced)
-----------------------------------------------
Jika kedua opsi di atas tidak bekerja:

```bash
# Activate venv
venv\Scripts\activate

# Clear pip cache
pip cache purge

# Install one by one
pip install --no-cache-dir Flask==3.0.0
pip install --no-cache-dir Flask-CORS==4.0.0
pip install --no-cache-dir --prefer-binary opencv-python
pip install --no-cache-dir --prefer-binary numpy
pip install --no-cache-dir --prefer-binary Pillow
pip install --no-cache-dir --prefer-binary pandas
pip install --no-cache-dir --prefer-binary tqdm
pip install --no-cache-dir deepface

# Jalankan
python backend/app.py
```


ERROR SOLUTIONS:
================================================

ERROR 1: "ModuleNotFoundError: No module named 'flask'"
SOLUSI:
- Pastikan venv sudah activate (prompt harus mulai dengan (venv))
- Install ulang: pip install Flask==3.0.0

ERROR 2: "Could not find a version that satisfies the requirement"
SOLUSI:
- Downgrade Python ke 3.12 (RECOMMENDED)
- ATAU gunakan Opsi 2: Install satu per satu

ERROR 3: "OpenCV installation error"
SOLUSI:
pip install --no-cache-dir --prefer-binary opencv-python

ERROR 4: "TensorFlow/Keras error"
SOLUSI:
- DeepFace akan auto-install TensorFlow
- Jika error, install manually:
pip install tensorflow keras

ERROR 5: Process stuck/hanging
SOLUSI:
- CTRL+C untuk stop
- Clear pip cache: pip cache purge
- Install dengan: pip install --no-cache-dir


PYTHON VERSION RECOMMENDATION:
================================================

✅ RECOMMENDED: Python 3.12 LTS
   - Full support untuk semua packages
   - Paling stabil untuk emotion detection

⚠️ OKAY: Python 3.11
   - Support yang baik
   - Slower download sedikit

❌ NOT RECOMMENDED: Python 3.13+
   - Belum semua package support
   - Banyak compatibility issues

✅ TESTED & WORKING:
   - Python 3.11.x
   - Python 3.12.x


COMMAND REFERENCE:
================================================

Create venv:
  python -m venv venv

Activate (Windows):
  venv\Scripts\activate

Activate (Linux/Mac):
  source venv/bin/activate

Check active:
  python --version
  pip list

Install requirements:
  pip install -r requirements.txt

Install specific version:
  pip install Flask==3.0.0

Install latest version:
  pip install Flask --upgrade

Clear cache:
  pip cache purge

Install with no cache:
  pip install --no-cache-dir package_name

List installed:
  pip list

Uninstall:
  pip uninstall package_name

Run app:
  python backend/app.py

Check Python:
  python --version


IF STILL STUCK:
================================================

1. Try Python 3.12 first (recommended)
2. Check your internet connection
3. Disable antivirus temporarily
4. Check disk space (min 2GB)
5. Update Windows (System > Settings > Update)
6. Restart computer
7. Try again with fresh install

Email untuk help:
support@smktelkomsidoarjo.sch.id


QUICK TEST:
================================================

Jika instalasi sudah selesai, test dengan:

python -c "import flask; import cv2; import deepface; print('✅ All imports OK!')"

Jika output: ✅ All imports OK!
Maka aplikasi siap dijalankan!


================================================
Semoga segera terselesaikan! 🚀
