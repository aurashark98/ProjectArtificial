"""
Logging configuration untuk Emotion Detection System
"""

import logging
import logging.handlers
import os
from datetime import datetime

def setup_logging(log_dir='logs'):
    """
    Setup logging configuration
    """
    
    # Create logs directory if not exists
    if not os.path.exists(log_dir):
        os.makedirs(log_dir)
    
    # Create logger
    logger = logging.getLogger(__name__)
    logger.setLevel(logging.DEBUG)
    
    # Log file path
    log_file = os.path.join(log_dir, f"emotion_detection_{datetime.now().strftime('%Y%m%d')}.log")
    
    # File handler
    file_handler = logging.handlers.RotatingFileHandler(
        log_file,
        maxBytes=10485760,  # 10MB
        backupCount=10
    )
    file_handler.setLevel(logging.DEBUG)
    
    # Console handler
    console_handler = logging.StreamHandler()
    console_handler.setLevel(logging.INFO)
    
    # Formatter
    formatter = logging.Formatter(
        '%(asctime)s - %(name)s - %(levelname)s - %(message)s',
        datefmt='%Y-%m-%d %H:%M:%S'
    )
    
    file_handler.setFormatter(formatter)
    console_handler.setFormatter(formatter)
    
    # Add handlers to logger
    logger.addHandler(file_handler)
    logger.addHandler(console_handler)
    
    return logger

# Initialize logger
logger = setup_logging()

class EmotionDetectionLogger:
    """
    Custom logger untuk Emotion Detection
    """
    
    def __init__(self):
        self.logger = logger
    
    def log_detection(self, emotion, confidence, faces_count, error=None):
        """Log emotion detection result"""
        if error:
            self.logger.error(f"Detection error: {error}")
        else:
            self.logger.info(
                f"Detection: emotion={emotion}, "
                f"confidence={confidence:.2f}, faces={faces_count}"
            )
    
    def log_camera_start(self, camera_id=None):
        """Log camera start"""
        self.logger.info(f"Camera started (ID: {camera_id})")
    
    def log_camera_stop(self):
        """Log camera stop"""
        self.logger.info("Camera stopped")
    
    def log_error(self, error_msg):
        """Log error"""
        self.logger.error(f"Error: {error_msg}")
    
    def log_warning(self, warning_msg):
        """Log warning"""
        self.logger.warning(f"Warning: {warning_msg}")
    
    def log_info(self, info_msg):
        """Log info"""
        self.logger.info(f"Info: {info_msg}")

# Global logger instance
detection_logger = EmotionDetectionLogger()
