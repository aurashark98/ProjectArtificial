"""
Test utilities untuk Emotion Detection System
"""

import cv2
import base64
from io import BytesIO

def create_test_image(width=640, height=480):
    """
    Membuat test image untuk testing
    """
    img = cv2.imread('sample_face.jpg')  # Ubah dengan path gambar wajah
    if img is None:
        # Buat image kosong jika file tidak ditemukan
        img = cv2.zeros((height, width, 3), dtype='uint8')
        cv2.putText(img, 'Test Image', (50, 100), cv2.FONT_HERSHEY_SIMPLEX, 1, (255, 255, 255), 2)
    
    return img

def image_to_base64(image):
    """
    Convert OpenCV image to base64
    """
    _, buffer = cv2.imencode('.jpg', image)
    img_str = base64.b64encode(buffer).decode()
    return f"data:image/jpeg;base64,{img_str}"

def test_emotion_detection_api():
    """
    Test emotion detection API
    """
    import requests
    
    # Create test image
    img = create_test_image()
    img_base64 = image_to_base64(img)
    
    # Send request to API
    response = requests.post('http://localhost:5000/detect-emotion', json={
        'image': img_base64
    })
    
    print("Response Status:", response.status_code)
    print("Response Body:", response.json())

def test_camera_access():
    """
    Test camera access
    """
    cap = cv2.VideoCapture(0)
    
    if not cap.isOpened():
        print("ERROR: Camera tidak dapat diakses")
        return False
    
    print("OK: Camera berhasil diakses")
    
    # Capture one frame
    ret, frame = cap.read()
    if ret:
        print(f"Frame size: {frame.shape}")
        cv2.imwrite('test_frame.jpg', frame)
        print("Test frame disimpan ke: test_frame.jpg")
    
    cap.release()
    return True

if __name__ == '__main__':
    print("Testing Emotion Detection System\n")
    
    print("1. Testing camera access...")
    if test_camera_access():
        print("   [PASS]\n")
    else:
        print("   [FAIL]\n")
    
    print("2. Testing API endpoint...")
    try:
        test_emotion_detection_api()
        print("   [PASS]\n")
    except Exception as e:
        print(f"   [FAIL] {str(e)}\n")
    
    print("Tests completed!")
