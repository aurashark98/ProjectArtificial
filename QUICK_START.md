# 🚀 QUICK START GUIDE

Panduan cepat untuk memulai aplikasi Deteksi Emosi dalam 5 menit!

---

## ⚡ Instalasi Super Cepat

### Windows
1. **Double-click** file `run.bat`
2. Tunggu hingga selesai
3. Buka browser: `http://localhost:5000`

Selesai! 🎉

### Linux/Mac
1. Buka Terminal
2. Jalankan: `bash run.sh`
3. Buka browser: `http://localhost:5000`

---

## 👤 Manual Installation (Jika run.bat/run.sh tidak berfungsi)

### Step 1: Buka Command Prompt / Terminal
```bash
cd deteksi_emosi
```

### Step 2: Buat Virtual Environment
```bash
# Windows
python -m venv venv
venv\Scripts\activate

# Linux/Mac
python3 -m venv venv
source venv/bin/activate
```

### Step 3: Install Dependencies
```bash
pip install -r requirements.txt
```

### Step 4: Jalankan Aplikasi
```bash
python backend/app.py
```

### Step 5: Buka Browser
```
http://localhost:5000
```

---

## 🎥 Cara Menggunakan

1. **Klik "Mulai Deteksi"**
   - Browser akan meminta akses kamera
   - Klik "Allow" atau "Izinkan"

2. **Arahkan Wajah ke Kamera**
   - Pastikan wajah terlihat jelas di frame
   - Pencahayaan yang baik membantu akurasi

3. **Lihat Hasil Real-time**
   - Emosi ditampilkan di sebelah kanan
   - Grafik menunjukkan semua emosi yang terdeteksi

4. **Hentikan Kapan Saja**
   - Klik tombol "Hentikan"

---

## ✅ Checklist Troubleshooting

| Masalah | Solusi |
|---------|--------|
| Browser tdk bisa akses | Pastikan URL: `http://localhost:5000` |
| Camera tidak bekerja | Berikan izin akses kamera di browser |
| Error "Module not found" | Install dependencies: `pip install -r requirements.txt` |
| Port 5000 sudah terpakai | Ubah port di `backend/app.py` |
| Emosi tidak terdeteksi | Pastikan wajah jelas, cukup besar, pencahayaan baik |

---

## 📚 Dokumentasi Lengkap

- **[README.md](README.md)** - Dokumentasi detail
- **[DEPLOYMENT.md](DEPLOYMENT.md)** - Cara deploy
- **[API_DOCUMENTATION.md](API_DOCUMENTATION.md)** - API reference
- **[PROJECT_STRUCTURE.md](PROJECT_STRUCTURE.md)** - Struktur file

---

## 🆘 Need Help?

### Common Issues

**Q: "Python is not recognized"**
```
A: Python belum di-install atau tidak ada di PATH
   Download dari: https://www.python.org/
   Saat install, pastikan check "Add Python to PATH"
```

**Q: "Permission denied" (Linux/Mac)**
```
A: Jalankan: chmod +x run.sh
   Kemudian: ./run.sh
```

**Q: "Camera not found"**
```
A: - Cek koneksi kamera
   - Buka Settings > Privacy > Camera > Allow
   - Restart browser
```

**Q: "Port 5000 already in use"**
```
A: Edit backend/app.py, ubah:
   app.run(..., port=5001)
   
   Kemudian akses: http://localhost:5001
```

---

## 🔧 Development Mode

Untuk development dengan auto-reload:

```python
# File: backend/app.py
if __name__ == '__main__':
    app.run(debug=True)  # Sudah diset ke True
```

Setiap perubahan file akan auto-reload (kecuali frontend files).

---

## 📊 Testing Aplikasi

Untuk test apakah semuanya berfungsi:

```bash
python test_utils.py
```

Output akan menunjukkan:
- ✓ Camera access status
- ✓ API endpoint status
- ✓ Image processing status

---

## 🎯 Next Steps

Setelah instalasi berhasil:

1. **Explore Features**
   - Coba berbagai ekspresi wajah
   - Test dengan cahaya berbeda
   - Switch camera (jika ada banyak kamera)

2. **Customize Appearance**
   - Edit warna di `frontend/static/style.css`
   - Ubah text di `frontend/templates/index.html`

3. **Production Deployment**
   - Ikuti panduan di `DEPLOYMENT.md`
   - Setup dengan Nginx/Gunicorn

4. **Integrate dengan Sistem Lain**
   - Lihat `API_DOCUMENTATION.md`
   - Build custom integrations

---

## 💡 Tips & Tricks

- **Pencahayaan:** Natural light lebih baik dari artificial
- **Distance:** Wajah harus 30-60 cm dari kamera
- **Multiple Faces:** Sistem akan detect semua wajah di frame
- **Performance:** Jika lambat, kurangi resolution
- **Logging:** Check `logs/` folder untuk error details

---

## 🎓 Learning Resources

- Pelajari tentang [DeepFace](https://github.com/serengalp/deepface)
- Understand [Flask](https://flask.palletsprojects.com/)
- Deep dive [OpenCV](https://docs.opencv.org/)
- Browser [APIs](https://developer.mozilla.org/en-US/docs/Web/API)

---

## 📝 Version Info

- **Application:** Emotion Detection v1.0
- **Python:** 3.8+
- **Flask:** 2.3.0
- **DeepFace:** 0.0.67

---

**Selamat! Anda siap menggunakan Sistem Deteksi Emosi! 🎉**

Jika ada pertanyaan, lihat dokumentasi lengkap atau hubungi support.

---

*Last Updated: November 2024*
