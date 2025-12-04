"""
Statistics tracking untuk Emotion Detection System
"""

from datetime import datetime
from collections import defaultdict
import json

class StatisticsTracker:
    """Track application statistics"""
    
    def __init__(self):
        self.start_time = datetime.now()
        self.detection_count = 0
        self.total_faces = 0
        self.emotion_counts = defaultdict(int)
        self.session_emotions = []
        self.errors_count = 0
        self.avg_confidence = 0.0
        self.total_confidence = 0.0
    
    def record_detection(self, emotions_dict, faces_count):
        """Record a detection"""
        self.detection_count += 1
        self.total_faces += faces_count
        
        if emotions_dict:
            dominant_emotion = max(emotions_dict, key=emotions_dict.get)
            self.emotion_counts[dominant_emotion] += 1
            confidence = emotions_dict[dominant_emotion]
            
            self.total_confidence += confidence
            self.avg_confidence = self.total_confidence / self.detection_count
            
            self.session_emotions.append({
                'timestamp': datetime.now().isoformat(),
                'emotion': dominant_emotion,
                'confidence': confidence,
                'faces': faces_count
            })
    
    def record_error(self):
        """Record an error"""
        self.errors_count += 1
    
    def get_statistics(self):
        """Get current statistics"""
        uptime = datetime.now() - self.start_time
        
        return {
            'uptime_seconds': uptime.total_seconds(),
            'total_detections': self.detection_count,
            'total_faces': self.total_faces,
            'total_errors': self.errors_count,
            'average_confidence': round(self.avg_confidence, 3),
            'emotion_distribution': dict(self.emotion_counts),
            'detections_per_minute': self._get_detections_per_minute(),
            'most_detected_emotion': self._get_most_detected_emotion(),
            'session_start': self.start_time.isoformat()
        }
    
    def get_emotion_statistics(self):
        """Get emotion-specific statistics"""
        total = sum(self.emotion_counts.values())
        
        emotion_stats = {}
        for emotion, count in self.emotion_counts.items():
            percentage = (count / total * 100) if total > 0 else 0
            emotion_stats[emotion] = {
                'count': count,
                'percentage': round(percentage, 2)
            }
        
        return emotion_stats
    
    def _get_detections_per_minute(self):
        """Calculate detections per minute"""
        uptime = datetime.now() - self.start_time
        minutes = max(uptime.total_seconds() / 60, 1)
        return round(self.detection_count / minutes, 2)
    
    def _get_most_detected_emotion(self):
        """Get most detected emotion"""
        if not self.emotion_counts:
            return None
        return max(self.emotion_counts, key=self.emotion_counts.get)
    
    def reset(self):
        """Reset statistics"""
        self.__init__()
    
    def export_json(self, filepath):
        """Export statistics to JSON file"""
        stats = self.get_statistics()
        with open(filepath, 'w') as f:
            json.dump(stats, f, indent=2)
    
    def export_csv(self, filepath):
        """Export session emotions to CSV"""
        import csv
        
        if not self.session_emotions:
            return
        
        with open(filepath, 'w', newline='') as f:
            writer = csv.DictWriter(
                f,
                fieldnames=['timestamp', 'emotion', 'confidence', 'faces']
            )
            writer.writeheader()
            writer.writerows(self.session_emotions)

class SessionStatistics:
    """Track session-specific statistics"""
    
    def __init__(self, session_id):
        self.session_id = session_id
        self.start_time = datetime.now()
        self.detections = []
        self.camera_status = 'idle'
    
    def log_detection(self, detection_data):
        """Log a detection"""
        self.detections.append({
            'timestamp': datetime.now().isoformat(),
            'data': detection_data
        })
    
    def set_camera_status(self, status):
        """Update camera status"""
        self.camera_status = status
    
    def get_duration(self):
        """Get session duration in seconds"""
        return (datetime.now() - self.start_time).total_seconds()
    
    def get_summary(self):
        """Get session summary"""
        return {
            'session_id': self.session_id,
            'start_time': self.start_time.isoformat(),
            'duration_seconds': self.get_duration(),
            'total_detections': len(self.detections),
            'camera_status': self.camera_status
        }

# Global tracker
_global_tracker = StatisticsTracker()

def get_tracker():
    """Get global statistics tracker"""
    return _global_tracker

def record_detection(emotions_dict, faces_count):
    """Record detection globally"""
    _global_tracker.record_detection(emotions_dict, faces_count)

def record_error():
    """Record error globally"""
    _global_tracker.record_error()

def get_statistics():
    """Get global statistics"""
    return _global_tracker.get_statistics()

def reset_statistics():
    """Reset global statistics"""
    _global_tracker.reset()
