# 📁 Struktur Project - Deteksi Emosi

```
deteksi_emosi/
│
├── backend/
│   ├── app.py                 # Flask main application
│   ├── config.py              # Configuration management
│   ├── logger.py              # Logging setup
│   └── utils.py               # Utility functions
│
├── frontend/
│   ├── templates/
│   │   └── index.html         # Main HTML page
│   │
│   └── static/
│       ├── style.css          # CSS styling
│       └── script.js          # JavaScript frontend logic
│
├── .env.example               # Example environment variables
├── requirements.txt            # Python dependencies
├── run.bat                     # Windows startup script
├── run.sh                      # Linux/Mac startup script
├── test_utils.py              # Testing utilities
├── README.md                   # Main documentation
├── DEPLOYMENT.md              # Deployment guide
└── API_DOCUMENTATION.md       # API reference

```

## 📄 Penjelasan File

### Backend Files

#### `backend/app.py`
- **Tujuan:** Flask application utama
- **Fitur:**
  - Endpoint `/detect-emotion` untuk deteksi emosi
  - Endpoint `/health` untuk health check
  - Integrasi dengan DeepFace untuk AI detection
  - CORS support untuk frontend

#### `backend/config.py`
- **Tujuan:** Manajemen konfigurasi aplikasi
- **Fitur:**
  - Development, Production, Testing config
  - Load dari environment variables
  - Default values untuk semua settings

#### `backend/logger.py`
- **Tujuan:** Logging dan monitoring
- **Fitur:**
  - Rotating file handler
  - Console output
  - Custom emotion detection logger
  - Error dan warning tracking

#### `backend/utils.py`
- **Tujuan:** Utility functions dan helper classes
- **Kelas:**
  - `ImageProcessor` - Image manipulation
  - `ImageEncoder` - Base64 encoding/decoding
  - `FaceProcessor` - Face detection
  - `StatisticsCalculator` - Statistics calculation
  - `ValidationHelper` - Data validation

### Frontend Files

#### `frontend/templates/index.html`
- **Tujuan:** Main HTML page
- **Fitur:**
  - Video element untuk live camera feed
  - Control buttons (Start, Stop, Switch Camera)
  - Statistics display
  - Emotion bars dan detection log
  - Responsive design

#### `frontend/static/style.css`
- **Tujuan:** Styling dan layout
- **Fitur:**
  - Modern gradient design
  - Responsive grid layout
  - Smooth animations
  - Custom scrollbar styling
  - Mobile optimization

#### `frontend/static/script.js`
- **Tujuan:** Frontend logic
- **Kelas:**
  - `EmotionDetector` - Main detection class
- **Fitur:**
  - Camera access handling
  - Real-time frame capture
  - API communication
  - Result display
  - Log management

### Configuration Files

#### `.env.example`
```
Contoh environment variables untuk:
- Flask settings
- Server configuration
- Camera settings
- Detection parameters
```

#### `requirements.txt`
```
Daftar Python dependencies:
- Flask 2.3.0
- Flask-CORS 4.0.0
- opencv-python 4.7.0
- deepface 0.0.67
- Werkzeug 2.3.0
- dll
```

### Startup Scripts

#### `run.bat` (Windows)
- Automatic virtual environment creation
- Dependency installation
- Application startup
- User-friendly interface

#### `run.sh` (Linux/Mac)
- Same functionality as run.bat
- Shell script format
- Executable permission needed

### Documentation

#### `README.md`
Dokumentasi lengkap mencakup:
- Fitur utama
- Instalasi
- Cara penggunaan
- Troubleshooting

#### `DEPLOYMENT.md`
Panduan deployment:
- Local development
- Windows standalone
- Network deployment
- Docker deployment
- Heroku deployment
- Production setup
- Security checklist

#### `API_DOCUMENTATION.md`
Referensi API lengkap:
- Endpoint documentation
- Request/Response format
- Error handling
- Code examples

### Test Files

#### `test_utils.py`
Testing utilities untuk:
- Camera access testing
- API endpoint testing
- Image processing testing

---

## 🔄 Data Flow

```
┌──────────────────────────────────────────────────────────┐
│                    User Browser                           │
│  ┌────────────────────────────────────────────────────┐   │
│  │          Frontend (HTML/CSS/JS)                    │   │
│  │  - Camera access handling                          │   │
│  │  - Video frame capture                             │   │
│  │  - Base64 encoding                                 │   │
│  └────────────────────────────────────────────────────┘   │
└──────────────────────┬───────────────────────────────────┘
                       │ HTTP POST (base64 image)
                       ↓
┌──────────────────────────────────────────────────────────┐
│                    Flask Server                           │
│  ┌────────────────────────────────────────────────────┐   │
│  │        app.py - /detect-emotion endpoint           │   │
│  │  1. Receive base64 image                           │   │
│  │  2. Decode image                                   │   │
│  │  3. Detect faces (OpenCV)                          │   │
│  │  4. Analyze emotions (DeepFace)                    │   │
│  │  5. Return JSON results                            │   │
│  └────────────────────────────────────────────────────┘   │
│                       │                                    │
│  ┌────────────────────┴────────────────────────────────┐   │
│  │  Supporting Modules                                 │   │
│  │  - config.py (Configuration)                        │   │
│  │  - logger.py (Logging)                              │   │
│  │  - utils.py (Utilities)                             │   │
│  └────────────────────────────────────────────────────┘   │
└──────────────────────┬───────────────────────────────────┘
                       │ HTTP Response (JSON)
                       ↓
┌──────────────────────────────────────────────────────────┐
│                    User Browser                           │
│  ┌────────────────────────────────────────────────────┐   │
│  │          Frontend Processing                        │   │
│  │  - Parse JSON response                             │   │
│  │  - Update statistics display                       │   │
│  │  - Draw emotion bars                               │   │
│  │  - Update detection log                            │   │
│  └────────────────────────────────────────────────────┘   │
└──────────────────────────────────────────────────────────┘
```

---

## 🎯 File Dependencies

```
app.py
├── backend/config.py
├── backend/logger.py
├── backend/utils.py (optional)
├── OpenCV (cv2)
├── Flask
├── DeepFace
└── Flask-CORS

index.html
├── static/style.css
└── static/script.js

script.js
└── (backend app.py endpoints)

style.css
└── (no dependencies)
```

---

## 📊 File Sizes (Approximate)

| File | Size |
|------|------|
| app.py | 8 KB |
| config.py | 2 KB |
| logger.py | 3 KB |
| utils.py | 12 KB |
| index.html | 15 KB |
| style.css | 25 KB |
| script.js | 10 KB |
| README.md | 20 KB |
| DEPLOYMENT.md | 25 KB |
| API_DOCUMENTATION.md | 20 KB |

**Total (without dependencies):** ~140 KB

---

## 🔐 Important Files to Protect

- `.env` - Contains sensitive configuration
- `secret_key` values - Never commit to git
- Database files (if added) - Sensitive data

---

## 📝 File Editing Guidelines

### Never Edit
- Dependencies in `requirements.txt` without testing
- Hardcoded paths

### Be Careful With
- `app.py` - Changing endpoints will break frontend
- `script.js` - Typos will break functionality
- `style.css` - CSS errors will break layout

### Safe to Customize
- Colors in `style.css`
- Text in `index.html`
- Configuration in `.env`
- Port numbers in `app.py`

---

**Updated: November 2024**
