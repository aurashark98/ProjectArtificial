# API DOCUMENTATION - Deteksi Emosi

## Base URL
```
http://localhost:5000
```

## Authentication
Tidak ada authentication yang diperlukan (development version).

---

## Endpoints

### 1. Root Endpoint
```
GET /
```

**Description:** Mengembalikan halaman HTML utama

**Response:**
- Status: 200
- Content-Type: text/html
- Body: HTML page

---

### 2. Emotion Detection
```
POST /detect-emotion
```

**Description:** Mendeteksi emosi dari image yang dikirim

**Headers:**
```
Content-Type: application/json
```

**Request Body:**
```json
{
  "image": "data:image/jpeg;base64,/9j/4AAQSkZJRg..."
}
```

**Parameters:**
| Parameter | Type | Required | Description |
|-----------|------|----------|-------------|
| image | string | Yes | Base64 encoded image (with or without data URI prefix) |

**Response (Success):**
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
        "angry": 0.001,
        "disgust": 0.001,
        "fear": 0.002,
        "happy": 0.950,
        "neutral": 0.020,
        "sad": 0.015,
        "surprise": 0.011
      }
    }
  ],
  "faces_count": 1
}
```

**Response (Error):**
```json
{
  "success": false,
  "error": "Invalid image"
}
```

**Status Codes:**
| Code | Meaning |
|------|---------|
| 200 | Success |
| 400 | Bad request (invalid image) |
| 500 | Server error |

**Response Fields:**
| Field | Type | Description |
|-------|------|-------------|
| success | boolean | Whether request was successful |
| detections | array | Array of detected faces with emotions |
| faces_count | integer | Total number of faces detected |
| x | integer | X coordinate of face in image |
| y | integer | Y coordinate of face in image |
| width | integer | Width of face bounding box |
| height | integer | Height of face bounding box |
| emotion | string | Dominant emotion detected |
| emoji | string | Emoji representation of emotion |
| confidence | float | Confidence score (0.0 - 1.0) |
| all_emotions | object | Confidence scores for all emotions |

**Example Request (cURL):**
```bash
curl -X POST http://localhost:5000/detect-emotion \
  -H "Content-Type: application/json" \
  -d '{
    "image": "data:image/jpeg;base64,/9j/4AAQSkZJRg..."
  }'
```

**Example Request (Python):**
```python
import requests
import base64

# Read image
with open('image.jpg', 'rb') as f:
    image_data = base64.b64encode(f.read()).decode()

# Send request
response = requests.post(
    'http://localhost:5000/detect-emotion',
    json={'image': f'data:image/jpeg;base64,{image_data}'}
)

print(response.json())
```

**Example Request (JavaScript):**
```javascript
const canvas = document.getElementById('canvas');
const imageData = canvas.toDataURL('image/jpeg', 0.8);

fetch('/detect-emotion', {
  method: 'POST',
  headers: {
    'Content-Type': 'application/json'
  },
  body: JSON.stringify({
    image: imageData
  })
})
.then(response => response.json())
.then(data => console.log(data));
```

---

### 3. Health Check
```
GET /health
```

**Description:** Memeriksa status server

**Response:**
```json
{
  "status": "healthy"
}
```

**Status Codes:**
| Code | Meaning |
|------|---------|
| 200 | Server is healthy |

---

## Emotion Types

Berikut adalah tipe emosi yang dapat dideteksi:

| Code | Name | Emoji | Description |
|------|------|-------|-------------|
| angry | Marah | 😠 | Ekspresi kemarahan atau kesal |
| disgust | Jijik | 🤢 | Ekspresi penolakan atau kemuakan |
| fear | Takut | 😨 | Ekspresi ketakutan atau kecemasan |
| happy | Senang | 😊 | Ekspresi kebahagiaan atau tersenyum |
| neutral | Netral | 😐 | Ekspresi wajah normal tanpa emosi khusus |
| sad | Sedih | 😢 | Ekspresi duka atau kesedihan |
| surprise | Terkejut | 😲 | Ekspresi terkejut atau terheran-heran |

---

## Image Format

### Supported Formats
- JPEG
- PNG
- BMP

### Encoding
Gambar harus diunggah sebagai Base64 string dengan format:
```
data:image/jpeg;base64,{base64_encoded_data}
```

Atau hanya base64 data tanpa prefix:
```
{base64_encoded_data}
```

### Size Recommendations
- **Minimum:** 50x50 pixels
- **Recommended:** 640x480 pixels
- **Maximum:** 4096x4096 pixels
- **File Size Limit:** 16MB

---

## Rate Limiting

Tidak ada rate limiting di development mode. 

Untuk production, disarankan menambahkan:
- Max requests per second
- Max file size
- Timeout untuk setiap request

---

## Error Handling

### Common Errors

**400 - Bad Request**
```json
{
  "success": false,
  "error": "Invalid image"
}
```

**500 - Server Error**
```json
{
  "success": false,
  "error": "Internal server error"
}
```

### Error Codes
| Code | Message | Solution |
|------|---------|----------|
| Invalid image | Image tidak dapat didecode | Pastikan image format benar dan tidak corrupt |
| No faces detected | Tidak ada wajah terdeteksi | Arahkan wajah ke kamera |
| Detection failed | Proses deteksi gagal | Coba lagi atau restart aplikasi |

---

## Usage Examples

### Python
```python
import requests
from PIL import Image
import base64
from io import BytesIO

def detect_emotion(image_path):
    # Read image
    with open(image_path, 'rb') as f:
        image_data = base64.b64encode(f.read()).decode()
    
    # Send request
    response = requests.post(
        'http://localhost:5000/detect-emotion',
        json={'image': f'data:image/jpeg;base64,{image_data}'}
    )
    
    if response.status_code == 200:
        result = response.json()
        if result['success']:
            for detection in result['detections']:
                print(f"Emosi: {detection['emotion']}")
                print(f"Confidence: {detection['confidence']:.2%}")
        else:
            print(f"Error: {result['error']}")
    else:
        print(f"Request failed with status {response.status_code}")

# Usage
detect_emotion('face.jpg')
```

### JavaScript
```javascript
async function detectEmotion(videoElement) {
  const canvas = document.createElement('canvas');
  canvas.width = videoElement.videoWidth;
  canvas.height = videoElement.videoHeight;
  
  const ctx = canvas.getContext('2d');
  ctx.drawImage(videoElement, 0, 0);
  
  const imageData = canvas.toDataURL('image/jpeg', 0.8);
  
  try {
    const response = await fetch('/detect-emotion', {
      method: 'POST',
      headers: {'Content-Type': 'application/json'},
      body: JSON.stringify({image: imageData})
    });
    
    const result = await response.json();
    
    if (result.success) {
      result.detections.forEach(detection => {
        console.log(`Emotion: ${detection.emotion}`);
        console.log(`Confidence: ${(detection.confidence * 100).toFixed(2)}%`);
      });
    }
  } catch (error) {
    console.error('Error:', error);
  }
}
```

---

## Troubleshooting

### Q: Deteksi selalu mengembalikan emosi yang sama
**A:** Coba ubah angle kamera atau kondisi pencahayaan

### Q: Tidak ada wajah yang terdeteksi
**A:** Pastikan wajah berada di tengah frame dan cukup besar

### Q: Response lambat
**A:** Kurangi resolusi image atau tingkatkan server resources

### Q: Error "Invalid image"
**A:** Pastikan image format adalah JPEG/PNG dan file tidak corrupt

---

## Performance Notes

- Deteksi rata-rata memerlukan **200-500ms** per image
- Semakin besar image, semakin lama prosesnya
- Multiple faces akan memerlukan waktu lebih lama

---

## Version Information

| Component | Version |
|-----------|---------|
| API | v1.0 |
| Framework | Flask 2.3.0 |
| DeepFace | 0.0.67 |
| OpenCV | 4.7.0 |

---

**Last Updated:** November 2024
