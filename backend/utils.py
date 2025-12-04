"""
Utility functions untuk Emotion Detection System
"""

import cv2
import numpy as np
import base64
from io import BytesIO

class ImageProcessor:
    """Handle image processing operations"""
    
    @staticmethod
    def resize_image(image, width=640, height=480):
        """Resize image to specific dimensions"""
        return cv2.resize(image, (width, height))
    
    @staticmethod
    def convert_to_rgb(image):
        """Convert BGR to RGB"""
        return cv2.cvtColor(image, cv2.COLOR_BGR2RGB)
    
    @staticmethod
    def convert_to_grayscale(image):
        """Convert to grayscale"""
        return cv2.cvtColor(image, cv2.COLOR_BGR2GRAY)
    
    @staticmethod
    def enhance_contrast(image, alpha=1.5, beta=30):
        """Enhance image contrast"""
        enhanced = cv2.convertScaleAbs(image, alpha=alpha, beta=beta)
        return enhanced
    
    @staticmethod
    def apply_gaussian_blur(image, kernel_size=(5, 5)):
        """Apply Gaussian blur"""
        return cv2.GaussianBlur(image, kernel_size, 0)
    
    @staticmethod
    def normalize_image(image):
        """Normalize image"""
        return cv2.normalize(image, None, 0, 255, cv2.NORM_MINMAX)

class ImageEncoder:
    """Handle image encoding/decoding"""
    
    @staticmethod
    def base64_to_image(base64_string):
        """Decode base64 image to OpenCV format"""
        try:
            # Remove data URI prefix if present
            if ',' in base64_string:
                base64_string = base64_string.split(',')[1]
            
            # Decode
            img_data = base64.b64decode(base64_string)
            nparr = np.frombuffer(img_data, np.uint8)
            image = cv2.imdecode(nparr, cv2.IMREAD_COLOR)
            
            return image
        except Exception as e:
            print(f"Error decoding image: {e}")
            return None
    
    @staticmethod
    def image_to_base64(image, quality=80):
        """Encode OpenCV image to base64"""
        try:
            _, buffer = cv2.imencode('.jpg', image, [cv2.IMWRITE_JPEG_QUALITY, quality])
            img_str = base64.b64encode(buffer).decode()
            return f"data:image/jpeg;base64,{img_str}"
        except Exception as e:
            print(f"Error encoding image: {e}")
            return None

class FaceProcessor:
    """Handle face-related operations"""
    
    def __init__(self):
        self.face_cascade = cv2.CascadeClassifier(
            cv2.data.haarcascades + 'haarcascade_frontalface_default.xml'
        )
    
    def detect_faces(self, image, scale_factor=1.3, min_neighbors=5, min_size=(50, 50)):
        """
        Detect faces in image
        
        Returns:
            List of face coordinates (x, y, w, h)
        """
        gray = cv2.cvtColor(image, cv2.COLOR_BGR2GRAY)
        faces = self.face_cascade.detectMultiScale(
            gray,
            scaleFactor=scale_factor,
            minNeighbors=min_neighbors,
            minSize=min_size
        )
        return faces
    
    def draw_face_rectangle(self, image, faces, color=(0, 255, 0), thickness=2):
        """Draw rectangles around detected faces"""
        result = image.copy()
        for (x, y, w, h) in faces:
            cv2.rectangle(result, (x, y), (x+w, y+h), color, thickness)
        return result
    
    def crop_face(self, image, x, y, w, h):
        """Crop face region from image"""
        return image[y:y+h, x:x+w]
    
    def get_face_center(self, x, y, w, h):
        """Get center point of face"""
        return (x + w//2, y + h//2)

class StatisticsCalculator:
    """Calculate statistics from emotions"""
    
    @staticmethod
    def get_dominant_emotion(emotions_dict):
        """Get emotion with highest confidence"""
        if not emotions_dict:
            return None
        return max(emotions_dict, key=emotions_dict.get)
    
    @staticmethod
    def get_confidence(emotions_dict, emotion):
        """Get confidence for specific emotion"""
        return emotions_dict.get(emotion, 0.0)
    
    @staticmethod
    def calculate_emotion_distribution(emotions_list):
        """Calculate emotion distribution from list"""
        if not emotions_list:
            return {}
        
        distribution = {}
        total = len(emotions_list)
        
        for emotion in emotions_list:
            distribution[emotion] = distribution.get(emotion, 0) + 1
        
        # Convert to percentage
        for emotion in distribution:
            distribution[emotion] = (distribution[emotion] / total) * 100
        
        return distribution
    
    @staticmethod
    def average_confidence(detections):
        """Calculate average confidence from detections"""
        if not detections:
            return 0.0
        
        total_confidence = sum(d.get('confidence', 0) for d in detections)
        return total_confidence / len(detections)

class ValidationHelper:
    """Validate data and parameters"""
    
    @staticmethod
    def validate_image(image):
        """Validate image"""
        if image is None:
            return False, "Image is None"
        if not isinstance(image, np.ndarray):
            return False, "Image is not a numpy array"
        if image.size == 0:
            return False, "Image is empty"
        return True, "OK"
    
    @staticmethod
    def validate_confidence(confidence, threshold=0.0):
        """Validate confidence value"""
        if not isinstance(confidence, (int, float)):
            return False, "Confidence must be numeric"
        if confidence < 0 or confidence > 1:
            return False, "Confidence must be between 0 and 1"
        if confidence < threshold:
            return False, f"Confidence below threshold ({threshold})"
        return True, "OK"
    
    @staticmethod
    def validate_emotion(emotion, valid_emotions=None):
        """Validate emotion string"""
        if valid_emotions is None:
            valid_emotions = ['angry', 'disgust', 'fear', 'happy', 'neutral', 'sad', 'surprise']
        
        if not isinstance(emotion, str):
            return False, "Emotion must be string"
        if emotion not in valid_emotions:
            return False, f"Invalid emotion: {emotion}"
        return True, "OK"

# Utility functions
def get_emotion_emoji(emotion):
    """Get emoji for emotion"""
    emoji_map = {
        'angry': '😠',
        'disgust': '🤢',
        'fear': '😨',
        'happy': '😊',
        'neutral': '😐',
        'sad': '😢',
        'surprise': '😲',
        'unknown': '❓'
    }
    return emoji_map.get(emotion, '❓')

def get_emotion_color(emotion):
    """Get BGR color for emotion"""
    color_map = {
        'angry': (0, 0, 255),      # Red
        'disgust': (0, 128, 0),    # Green
        'fear': (128, 0, 128),     # Purple
        'happy': (0, 255, 255),    # Yellow
        'neutral': (128, 128, 128), # Gray
        'sad': (255, 0, 0),        # Blue
        'surprise': (0, 165, 255)  # Orange
    }
    return color_map.get(emotion, (255, 255, 255))

def format_confidence(confidence):
    """Format confidence to percentage string"""
    return f"{int(confidence * 100)}%"
