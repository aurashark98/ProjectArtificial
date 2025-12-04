"""
Error handling untuk Emotion Detection System
"""

class EmotionDetectionError(Exception):
    """Base exception untuk Emotion Detection"""
    pass

class ImageProcessingError(EmotionDetectionError):
    """Error saat processing image"""
    pass

class CameraAccessError(EmotionDetectionError):
    """Error saat akses camera"""
    pass

class ModelError(EmotionDetectionError):
    """Error saat inference model"""
    pass

class InvalidConfigError(EmotionDetectionError):
    """Error di configuration"""
    pass

class ErrorHandler:
    """Handle berbagai tipe error dengan graceful"""
    
    @staticmethod
    def handle_image_error(error):
        """Handle image-related errors"""
        error_map = {
            'invalid_format': 'Format image tidak valid. Gunakan JPEG atau PNG.',
            'corrupted_image': 'File image rusak atau corrupted.',
            'empty_image': 'File image kosong.',
            'too_large': 'File image terlalu besar. Max 16MB.',
            'decode_error': 'Gagal decode image. Cek format file.'
        }
        return error_map.get(str(error), 'Error processing image')
    
    @staticmethod
    def handle_detection_error(error):
        """Handle detection-related errors"""
        error_map = {
            'no_faces': 'Tidak ada wajah terdeteksi. Coba arahkan wajah ke kamera.',
            'low_confidence': 'Confidence terlalu rendah untuk deteksi akurat.',
            'model_load_error': 'Error loading model. Cek instalasi dependencies.',
            'inference_error': 'Error saat inference. Coba lagi.',
            'timeout': 'Detection timeout. Coba lagi dengan image yang lebih kecil.'
        }
        return error_map.get(str(error), 'Error during emotion detection')
    
    @staticmethod
    def handle_camera_error(error):
        """Handle camera-related errors"""
        error_map = {
            'no_camera': 'Tidak ada camera terdeteksi. Hubungkan camera dan coba lagi.',
            'camera_busy': 'Camera sedang digunakan aplikasi lain.',
            'permission_denied': 'Izin camera ditolak. Buka Settings > Privacy > Camera.',
            'camera_disconnected': 'Camera terputus. Hubungkan kembali camera.',
            'invalid_device': 'Device camera tidak valid.'
        }
        return error_map.get(str(error), 'Camera error occurred')
    
    @staticmethod
    def handle_server_error(error):
        """Handle server-related errors"""
        error_map = {
            'port_in_use': 'Port sudah digunakan. Ubah port di config.',
            'permission_denied': 'Permission denied. Jalankan dengan privilege.',
            'out_of_memory': 'Memory tidak cukup. Close aplikasi lain.',
            'disk_full': 'Disk penuh. Bersihkan storage.',
            'network_error': 'Network error. Cek koneksi internet.'
        }
        return error_map.get(str(error), 'Server error occurred')
    
    @staticmethod
    def get_user_friendly_message(error_type, error_detail):
        """Get user-friendly error message"""
        messages = {
            'image': ErrorHandler.handle_image_error(error_detail),
            'detection': ErrorHandler.handle_detection_error(error_detail),
            'camera': ErrorHandler.handle_camera_error(error_detail),
            'server': ErrorHandler.handle_server_error(error_detail)
        }
        return messages.get(error_type, 'An unknown error occurred')

class ResponseFormatter:
    """Format responses untuk API"""
    
    @staticmethod
    def success_response(data):
        """Format success response"""
        return {
            'success': True,
            'data': data
        }
    
    @staticmethod
    def error_response(error_message, status_code=400):
        """Format error response"""
        return {
            'success': False,
            'error': error_message
        }, status_code
    
    @staticmethod
    def detection_response(detections, faces_count):
        """Format detection response"""
        return {
            'success': True,
            'detections': detections,
            'faces_count': faces_count
        }

# Decorator untuk error handling
def handle_errors(func):
    """Decorator untuk handle errors di Flask routes"""
    def wrapper(*args, **kwargs):
        try:
            return func(*args, **kwargs)
        except ImageProcessingError as e:
            return ResponseFormatter.error_response(
                ErrorHandler.handle_image_error(str(e)), 400
            )
        except ModelError as e:
            return ResponseFormatter.error_response(
                ErrorHandler.handle_detection_error(str(e)), 400
            )
        except CameraAccessError as e:
            return ResponseFormatter.error_response(
                ErrorHandler.handle_camera_error(str(e)), 400
            )
        except Exception as e:
            return ResponseFormatter.error_response(
                f'Internal server error: {str(e)}', 500
            )
    
    wrapper.__name__ = func.__name__
    return wrapper
