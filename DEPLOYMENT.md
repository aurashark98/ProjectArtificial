# DEPLOYMENT GUIDE - Deteksi Emosi

## 🎯 Pilihan Deployment

Panduan ini mencakup berbagai cara untuk mendeploy aplikasi Deteksi Emosi.

---

## 1️⃣ LOCAL DEPLOYMENT (Development)

### Prasyarat
- Python 3.8+
- pip
- Browser modern

### Langkah-langkah

```bash
# 1. Buka terminal/command prompt
# 2. Navigate ke folder project
cd deteksi_emosi

# 3. Buat virtual environment
python -m venv venv

# 4. Activate virtual environment
# Windows:
venv\Scripts\activate
# Linux/Mac:
source venv/bin/activate

# 5. Install dependencies
pip install -r requirements.txt

# 6. Jalankan aplikasi
python backend/app.py

# 7. Buka browser
# http://localhost:5000
```

---

## 2️⃣ WINDOWS STANDALONE (Recommended untuk Lab)

### Menggunakan run.bat

Cukup double-click `run.bat` dan aplikasi akan otomatis:
- Membuat virtual environment
- Install dependencies
- Jalankan aplikasi

### Keuntungan
- ✅ Mudah digunakan
- ✅ Automatic setup
- ✅ Cocok untuk lab/classroom

---

## 3️⃣ NETWORK DEPLOYMENT

Untuk akses dari multiple devices di dalam network yang sama:

### Konfigurasi

Edit `backend/app.py`:

```python
if __name__ == '__main__':
    # Ganti dari:
    # app.run(debug=True, host='127.0.0.1', port=5000)
    
    # Menjadi:
    app.run(debug=True, host='0.0.0.0', port=5000)
```

### Akses

Dari device lain di network:
```
http://<IP_COMPUTER_SERVER>:5000
```

Contoh: `http://192.168.1.100:5000`

### Menemukan IP Address

**Windows:**
```cmd
ipconfig
# Cari "IPv4 Address"
```

**Linux/Mac:**
```bash
ifconfig
# Cari inet address
```

---

## 4️⃣ DOCKER DEPLOYMENT

### Prasyarat
- Docker installed
- Docker Compose (optional)

### Dockerfile

```dockerfile
FROM python:3.9-slim

WORKDIR /app

COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

COPY . .

ENV FLASK_APP=backend/app.py
ENV FLASK_ENV=production

EXPOSE 5000

CMD ["python", "backend/app.py"]
```

### Build dan Run

```bash
# Build image
docker build -t deteksi-emosi .

# Run container
docker run -p 5000:5000 --device /dev/video0 deteksi-emosi
```

---

## 5️⃣ HEROKU DEPLOYMENT

### Prasyarat
- Heroku account
- Heroku CLI

### Langkah-langkah

```bash
# 1. Login ke Heroku
heroku login

# 2. Create app
heroku create deteksi-emosi-smk

# 3. Add Procfile
# Konten Procfile:
# web: gunicorn backend.app:app

# 4. Deploy
git push heroku main

# 5. Open app
heroku open
```

**Catatan**: Camera tidak akan bekerja di Heroku karena tidak ada hardware video

---

## 6️⃣ PRODUCTION SETUP (Nginx + Gunicorn)

### Install Production Dependencies

```bash
pip install gunicorn nginx
```

### Konfigurasi Gunicorn

```bash
gunicorn --workers 4 --bind 0.0.0.0:5000 backend.app:app
```

### Konfigurasi Nginx

File: `/etc/nginx/sites-available/deteksi-emosi`

```nginx
server {
    listen 80;
    server_name your_domain.com;

    location / {
        proxy_pass http://127.0.0.1:5000;
        proxy_set_header Host $host;
        proxy_set_header X-Real-IP $remote_addr;
    }

    location /static {
        alias /path/to/frontend/static;
    }
}
```

### Enable Site

```bash
sudo ln -s /etc/nginx/sites-available/deteksi-emosi /etc/nginx/sites-enabled/
sudo nginx -t
sudo systemctl restart nginx
```

---

## 7️⃣ RASPBERRY PI DEPLOYMENT

### Instalasi

```bash
# Install Python3 dan pip
sudo apt-get update
sudo apt-get install python3 python3-pip

# Install system dependencies
sudo apt-get install libatlas-base-dev libjasper-dev libtiff5 libjasper1 libharfbuzz0b libwebp6

# Clone/copy project
git clone <your-repo>
cd deteksi_emosi

# Setup virtual environment
python3 -m venv venv
source venv/bin/activate

# Install requirements (ini mungkin memakan waktu)
pip install -r requirements.txt

# Jalankan
python backend/app.py
```

### Akses

```
http://<raspberry-pi-ip>:5000
```

---

## 🔒 SECURITY CHECKLIST

Sebelum production deployment:

- [ ] Ubah `SECRET_KEY` di Flask
- [ ] Set `FLASK_DEBUG=False`
- [ ] Gunakan HTTPS (SSL certificate)
- [ ] Setup firewall
- [ ] Limit file upload size
- [ ] Enable CORS security
- [ ] Regular security updates

### Ubah SECRET_KEY

```python
import secrets
print(secrets.token_hex(32))
```

Gunakan output tersebut sebagai `SECRET_KEY`.

---

## 🚀 PERFORMANCE OPTIMIZATION

### Disable Debug Mode

```python
# app.py
app.run(debug=False)  # Set ke False untuk production
```

### Increase Workers

```bash
gunicorn --workers 8 backend.app:app
```

### Enable Caching

```python
from flask_caching import Cache

cache = Cache(app, config={'CACHE_TYPE': 'simple'})

@app.route('/detect-emotion', methods=['POST'])
@cache.cached(timeout=1)
def detect_emotion():
    # ...
```

### Optimize Images

```python
# Kurangi quality untuk lebih cepat
_, buffer = cv2.imencode('.jpg', frame, [cv2.IMWRITE_JPEG_QUALITY, 60])
```

---

## 📊 MONITORING

### Log Files

```bash
# Linux/Mac - Real-time log
tail -f application.log

# Windows - View recent logs
type application.log | more
```

### Health Check

```bash
curl http://localhost:5000/health
```

### Resource Monitoring

```bash
# CPU dan Memory usage
top  # Linux
Task Manager  # Windows
```

---

## 🔧 TROUBLESHOOTING

### Port Already in Use

```bash
# Find process using port 5000
# Windows:
netstat -ano | findstr :5000

# Linux/Mac:
lsof -i :5000

# Kill process
# Windows:
taskkill /PID <PID> /F

# Linux/Mac:
kill -9 <PID>
```

### Camera Not Found

- Check camera connection
- Verify device permissions
- Try different device ID in app.py

### Out of Memory

- Reduce image resolution
- Increase detection interval
- Use lightweight models

---

## 📞 SUPPORT

Untuk bantuan deployment:
- Email: tech-support@smktelkomsidoarjo.sch.id
- Dokumentasi: README.md

---

**Updated: November 2024**
