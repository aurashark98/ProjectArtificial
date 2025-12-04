# 🎭 Sistem Deteksi Emosi - SMK Telkom Sidoarjo

Aplikasi web real-time untuk mendeteksi emosi manusia menggunakan kamera. Dikembangkan khusus untuk SMK Telkom Sidoarjo sebagai proyek pembelajaran penggunaan teknologi AI dan Computer Vision.

## ✨ Fitur Utama

- **Deteksi Emosi Real-time**: Mendeteksi emosi dari wajah secara langsung melalui kamera
- **Interface Modern**: Desain responsif dan user-friendly
- **Multiple Camera Support**: Mendukung penggunaan beberapa kamera
- **Detailed Statistics**: Menampilkan statistik lengkap untuk setiap emosi
- **Detection Log**: Pencatatan semua deteksi yang terjadi
- **High Accuracy**: Menggunakan model DeepFace untuk akurasi tinggi

## 🎯 Emosi yang Dapat Dideteksi

1. **😊 Senang (Happy)** - Ekspresi bahagia dan tersenyum
2. **😢 Sedih (Sad)** - Ekspresi duka atau kesedihan
3. **😠 Marah (Angry)** - Ekspresi kemarahan atau kesal
4. **😲 Terkejut (Surprise)** - Ekspresi terkejut atau terheran-heran
5. **😨 Takut (Fear)** - Ekspresi ketakutan atau kecemasan
6. **🤢 Jijik (Disgust)** - Ekspresi penolakan atau kemuakan
7. **😐 Netral (Neutral)** - Ekspresi wajah normal tanpa emosi khusus

## 📋 Persyaratan Sistem

### Hardware
- Komputer dengan kamera built-in atau eksternal
- RAM minimal 4GB
- Processor modern (Intel i5/AMD Ryzen 5 atau lebih baik)

### Software
- Python 3.8 atau lebih baru
- pip (Python package manager)
- Browser modern (Chrome, Firefox, Edge, dll)

## 🚀 Instalasi

### 1. Clone atau Download Project
```bash
cd deteksi_emosi
```

### 2. Buat Virtual Environment (Opsional tapi Recommended)
```bash
# Windows
python -m venv venv
venv\Scripts\activate

# Linux/Mac
python3 -m venv venv
source venv/bin/activate
```

### 3. Install Dependencies
```bash
pip install -r requirements.txt
```

**Catatan**: Instalasi `deepface` dan `face-recognition` mungkin memerlukan waktu karena ukuran librarinya cukup besar dan memerlukan model pre-trained yang perlu diunduh.

### 4. Jalankan Aplikasi
```bash
python backend/app.py
```

Output akan menampilkan:
```
 * Running on http://127.0.0.1:5000
```

### 5. Buka di Browser
Buka browser Anda dan akses:
```
http://localhost:5000
```

## 📖 Cara Penggunaan

1. **Jalankan Aplikasi**
   - Pastikan Python dan dependencies telah terinstall
   - Jalankan `python backend/app.py`

2. **Akses Website**
   - Buka browser dan pergi ke `http://localhost:5000`
   - Berikan izin akses kamera ketika diminta

3. **Mulai Deteksi**
   - Klik tombol "Mulai Deteksi" untuk mengaktifkan kamera
   - Arahkan wajah ke kamera
   - Sistem akan otomatis mendeteksi emosi

4. **Lihat Hasil**
   - Hasil deteksi ditampilkan secara real-time
   - Grafik menunjukkan persentase setiap emosi
   - Log mencatat setiap deteksi yang terjadi

5. **Ganti Kamera** (opsional)
   - Klik "Ganti Kamera" untuk beralih ke kamera lain jika tersedia

6. **Hentikan Deteksi**
   - Klik "Hentikan" untuk mematikan kamera

## 🏗️ Struktur Project

```
deteksi_emosi/
├── backend/
│   └── app.py                 # Flask application & API endpoints
├── frontend/
│   ├── templates/
│   │   └── index.html         # HTML template
│   └── static/
│       ├── style.css          # Styling
│       └── script.js          # Frontend logic
├── requirements.txt            # Python dependencies
└── README.md                   # Dokumentasi
```

## 🔧 Konfigurasi

### Mengubah Port
Edit di `backend/app.py`:
```python
if __name__ == '__main__':
    app.run(debug=True, host='0.0.0.0', port=5000)  # Ubah 5000 ke port yang diinginkan
```

### Mengubah Frekuensi Deteksi
Edit di `frontend/static/script.js` pada method `startDetection()`:
```javascript
this.detectionInterval = setInterval(() => this.captureAndDetect(), 500);
// Ubah 500 (ms) ke nilai yang diinginkan
```

## 🔌 API Endpoints

### POST `/detect-emotion`
Mendeteksi emosi dari gambar

**Request:**
```json
{
  "image": "data:image/jpeg;base64,/9j/4AAQSkZ..."
}
```

**Response:**
```json
{
  "success": true,
  "detections": [
    {
      "x": 100,
      "y": 150,
      "width": 200,
      "height": 250,
      "emotion": "happy",
      "emoji": "😊",
      "confidence": 0.95,
      "all_emotions": {
        "happy": 0.95,
        "neutral": 0.03,
        "sad": 0.01,
        ...
      }
    }
  ],
  "faces_count": 1
}
```

### GET `/health`
Memeriksa status server

**Response:**
```json
{
  "status": "healthy"
}
```

## ⚡ Troubleshooting

### Error: "ModuleNotFoundError: No module named 'deepface'"
**Solusi:**
```bash
pip install deepface --upgrade
```

### Error: "Cannot find camera"
**Solusi:**
- Pastikan kamera terhubung dengan benar
- Cek perizinan aplikasi ke kamera di system settings
- Restart browser

### Aplikasi Lambat
**Solusi:**
- Tingkatkan interval deteksi (ubah nilai di script.js)
- Tutup aplikasi lain yang menggunakan banyak resource
- Gunakan komputer dengan spesifikasi lebih tinggi

### Port sudah digunakan
**Solusi:**
```bash
# Ubah port di app.py atau gunakan port lain
python backend/app.py  # Jalankan dengan port berbeda di code
```

## 📊 Monitoring

Aplikasi mencatat setiap aktivitas di log:
- Wajah yang terdeteksi
- Emosi yang diidentifikasi
- Tingkat kepercayaan deteksi

Semua data tersimpan dalam browser Anda dan tidak dikirim ke server eksternal.

## 🛡️ Privacy & Security

- **Tidak ada penyimpanan data wajah**: Video langsung diproses dan tidak disimpan
- **Processing lokal**: Semua deteksi dilakukan di server lokal Anda
- **Enkripsi komunikasi**: Data ditransmisikan melalui HTTPS (untuk deployment production)

## 📝 Lisensi

Project ini dibuat untuk keperluan pendidikan di SMK Telkom Sidoarjo.

## 👨‍💼 Kontak & Support

Untuk pertanyaan atau masalah teknis:
- **Email**: support@smktelkomsidoarjo.sch.id
- **Website**: https://www.smktelkomsidoarjo.sch.id

## 🚀 Pengembangan Lanjutan

Fitur yang dapat ditambahkan di masa depan:
- [ ] Face recognition untuk identifikasi user
- [ ] Database untuk menyimpan riwayat deteksi
- [ ] Export hasil deteksi (CSV, PDF)
- [ ] Multi-face detection dengan tracking
- [ ] Real-time statistics dashboard
- [ ] Mobile application
- [ ] Cloud deployment

## 📚 Referensi Teknis

- [DeepFace Documentation](https://github.com/serengalp/deepface)
- [Flask Documentation](https://flask.palletsprojects.com/)
- [OpenCV Documentation](https://docs.opencv.org/)
- [Face Recognition Documentation](https://face-recognition.readthedocs.io/)

---

**Dikembangkan dengan ❤️ untuk SMK Telkom Sidoarjo**

Terakhir diupdate: November 2024
Version: 1.0.0
