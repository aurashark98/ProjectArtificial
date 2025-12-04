from flask import Flask, render_template, request, jsonify
from flask_cors import CORS
import base64
import threading
import time
import os
from werkzeug.utils import secure_filename

# Try importing heavy ML / CV libraries; if they fail, fall back to a "dev" mode
ML_AVAILABLE = True
try:
    import cv2
    import numpy as np
    from deepface import DeepFace
except Exception:
    # If any ML/CV import fails (common on a fresh Windows + Python 3.13 setup),
    # keep the web server running but skip ML processing.
    ML_AVAILABLE = False

CANDIDATE_TEMPLATES = '..\\frontend\\templates'
CANDIDATE_STATIC = '..\\frontend\\static'
app = Flask(__name__, template_folder=CANDIDATE_TEMPLATES, static_folder=CANDIDATE_STATIC)
CORS(app)

if ML_AVAILABLE:
    face_cascade = cv2.CascadeClassifier(cv2.data.haarcascades + 'haarcascade_frontalface_default.xml')
else:
    face_cascade = None

# Emoji mapping untuk emosi
EMOTION_EMOJIS = {
    'angry': '😠',
    'disgust': '🤢',
    'fear': '😨',
    'happy': '😊',
    'neutral': '😐',
    'sad': '😢',
    'surprise': '😲'
}

# Warna untuk berbagai emosi
EMOTION_COLORS = {
    'angry': (0, 0, 255),      # Red
    'disgust': (0, 128, 0),    # Green
    'fear': (128, 0, 128),     # Purple
    'happy': (0, 255, 255),    # Yellow
    'neutral': (128, 128, 128), # Gray
    'sad': (255, 0, 0),        # Blue
    'surprise': (0, 165, 255)  # Orange
}

@app.route('/')
def index():
    return render_template('index.html')

@app.route('/browser-detect')
def browser_detect():
    """Browser-based emotion detection using TensorFlow.js (no server-side ML required)"""
    return render_template('index_browser.html')

@app.route('/tracking-detect')
def tracking_detect():
    """Lightweight face detection using tracking.js"""
    return render_template('index_tracking.html')

@app.route('/ml5-detect')
def ml5_detect():
    """Multi-face detection with emotion using ml5.js"""
    return render_template('index_ml5.html')

@app.route('/detect-emotion', methods=['POST'])
def detect_emotion():
    """
    Deteksi emosi dari frame video yang dikirim sebagai base64
    """
    try:
        data = request.json
        image_data = data.get('image')
        
        # Decode base64 image
        if ',' in image_data:
            image_data = image_data.split(',')[1]
        
        # If ML/CV libs are not available, return a harmless empty result so the
        # frontend and server can be tested while the user fixes dependencies.
        if not ML_AVAILABLE:
            return jsonify({
                'success': True,
                'detections': [],
                'faces_count': 0,
                'note': 'running in dev mode (ML libraries unavailable)'
            })

        img_bytes = base64.b64decode(image_data)
        img_array = np.frombuffer(img_bytes, np.uint8)
        frame = cv2.imdecode(img_array, cv2.IMREAD_COLOR)

        if frame is None:
            return jsonify({'error': 'Invalid image'}), 400

        # Deteksi wajah
        gray = cv2.cvtColor(frame, cv2.COLOR_BGR2GRAY)
        faces = face_cascade.detectMultiScale(gray, 1.3, 5, minSize=(50, 50))

        detections = []

        if len(faces) > 0:
            for (x, y, w, h) in faces:
                # Crop wajah untuk analisis emosi
                face_roi = frame[y:y+h, x:x+w]

                try:
                    # Gunakan DeepFace untuk deteksi emosi
                    analysis = DeepFace.analyze(face_roi, actions=['emotion'], enforce_detection=False)
                    emotions = analysis[0]['emotion']
                    dominant_emotion = analysis[0]['dominant_emotion']

                    detections.append({
                        'x': int(x),
                        'y': int(y),
                        'width': int(w),
                        'height': int(h),
                        'emotion': dominant_emotion,
                        'emoji': EMOTION_EMOJIS.get(dominant_emotion, '😐'),
                        'confidence': round(emotions.get(dominant_emotion, 0), 2),
                        'all_emotions': {k: round(v, 2) for k, v in emotions.items()}
                    })
                except Exception as e:
                    detections.append({
                        'x': int(x),
                        'y': int(y),
                        'width': int(w),
                        'height': int(h),
                        'emotion': 'unknown',
                        'emoji': '❓',
                        'confidence': 0,
                        'error': str(e)
                    })

        return jsonify({
            'success': True,
            'detections': detections,
            'faces_count': len(faces)
        })
    
    except Exception as e:
        return jsonify({
            'success': False,
            'error': str(e)
        }), 500

@app.route('/health', methods=['GET'])
def health():
    return jsonify({'status': 'healthy'})


@app.route('/ml-status', methods=['GET'])
def ml_status():
    """Return whether ML/CV libraries are importable and their versions or errors.
    Useful for diagnosing why face detection is disabled.
    """
    import importlib

    info = {'ml_available': ML_AVAILABLE}

    try:
        mod = importlib.import_module('numpy')
        info['numpy'] = getattr(mod, '__version__', str(mod))
    except Exception as e:
        info['numpy_error'] = str(e)

    try:
        mod = importlib.import_module('cv2')
        info['cv2'] = getattr(mod, '__version__', str(mod))
    except Exception as e:
        info['cv2_error'] = str(e)

    try:
        mod = importlib.import_module('deepface')
        info['deepface'] = getattr(mod, '__version__', str(mod))
    except Exception as e:
        info['deepface_error'] = str(e)

    return jsonify(info)


@app.route('/upload-logo', methods=['POST'])
def upload_logo():
    """Simple endpoint to upload a logo image to the static folder.
    This accepts a multipart/form-data file field named 'logo' and saves it
    as `smk-logo-placeholder.png` in the static folder so templates display it.
    """
    if 'logo' not in request.files:
        return jsonify({'success': False, 'error': 'No file part named "logo"'}), 400

    file = request.files['logo']
    if file.filename == '':
        return jsonify({'success': False, 'error': 'No selected file'}), 400

    filename = secure_filename(file.filename)
    # We will overwrite the placeholder filename to keep templates unchanged
    save_path = os.path.join(app.static_folder, 'smk-logo-placeholder.png')
    try:
        file.save(save_path)
        return jsonify({'success': True, 'path': '/static/smk-logo-placeholder.png'})
    except Exception as e:
        return jsonify({'success': False, 'error': str(e)}), 500

if __name__ == '__main__':
    app.run(debug=True, host='0.0.0.0', port=5000)
