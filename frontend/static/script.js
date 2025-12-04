// Emotion Detection System
class EmotionDetector {
    constructor() {
        this.videoElement = document.getElementById('videoElement');
        this.startBtn = document.getElementById('startBtn');
        this.stopBtn = document.getElementById('stopBtn');
        this.cameraToggle = document.getElementById('cameraToggle');
        
        this.isRunning = false;
        this.detectionInterval = null;
        this.currentDeviceId = null;
        this.availableDevices = [];
        
        this.initEventListeners();
        this.getAvailableCameras();
    }

    initEventListeners() {
        this.startBtn.addEventListener('click', () => this.startDetection());
        this.stopBtn.addEventListener('click', () => this.stopDetection());
        this.cameraToggle.addEventListener('click', () => this.switchCamera());
    }

    async getAvailableCameras() {
        try {
            const devices = await navigator.mediaDevices.enumerateDevices();
            this.availableDevices = devices.filter(device => device.kind === 'videoinput');
            console.log('Available cameras:', this.availableDevices);
        } catch (error) {
            console.error('Error getting cameras:', error);
        }
    }

    async startDetection() {
        try {
            // Request camera access
            const constraints = {
                video: {
                    width: { ideal: 640 },
                    height: { ideal: 480 },
                    facingMode: 'user'
                },
                audio: false
            };

            if (this.currentDeviceId) {
                constraints.video.deviceId = { exact: this.currentDeviceId };
            }

            const stream = await navigator.mediaDevices.getUserMedia(constraints);
            this.videoElement.srcObject = stream;

            this.isRunning = true;
            this.startBtn.style.display = 'none';
            this.stopBtn.style.display = 'flex';
            this.updateStatus('Aktif', 'online');

            // Start detection loop
            this.detectionInterval = setInterval(() => this.captureAndDetect(), 500);

        } catch (error) {
            console.error('Error starting detection:', error);
            this.showNotification('Error: ' + error.message, 'error');
            this.updateStatus('Error', 'offline');
        }
    }

    stopDetection() {
        if (this.videoElement.srcObject) {
            const tracks = this.videoElement.srcObject.getTracks();
            tracks.forEach(track => track.stop());
            this.videoElement.srcObject = null;
        }

        this.isRunning = false;
        this.startBtn.style.display = 'flex';
        this.stopBtn.style.display = 'none';
        clearInterval(this.detectionInterval);
        this.updateStatus('Siap', 'idle');
        this.clearResults();
    }

    async switchCamera() {
        if (this.availableDevices.length <= 1) {
            this.showNotification('Hanya ada satu kamera yang tersedia', 'warning');
            return;
        }

        // Stop current
        if (this.isRunning) {
            this.stopDetection();
        }

        // Switch device
        const currentIndex = this.availableDevices.findIndex(
            d => d.deviceId === this.currentDeviceId
        );
        const nextIndex = (currentIndex + 1) % this.availableDevices.length;
        this.currentDeviceId = this.availableDevices[nextIndex].deviceId;

        // Restart
        await this.startDetection();
    }

    async captureAndDetect() {
        try {
            // Create canvas from video frame
            const canvas = document.createElement('canvas');
            canvas.width = this.videoElement.videoWidth;
            canvas.height = this.videoElement.videoHeight;
            
            const ctx = canvas.getContext('2d');
            ctx.drawImage(this.videoElement, 0, 0);

            // Convert to base64
            const imageData = canvas.toDataURL('image/jpeg', 0.8);

            // Send to backend
            const response = await fetch('/detect-emotion', {
                method: 'POST',
                headers: {
                    'Content-Type': 'application/json'
                },
                body: JSON.stringify({
                    image: imageData
                })
            });

            const result = await response.json();

            if (result.success) {
                this.displayResults(result);
                this.logDetection(result);
            }
        } catch (error) {
            console.error('Detection error:', error);
        }
    }

    displayResults(data) {
        // Update face count
        document.getElementById('facesCount').textContent = data.faces_count;

        if (data.detections.length > 0) {
            const firstDetection = data.detections[0];

            // Update dominant emotion
            const emotionEmojiMap = {
                'angry': '😠',
                'disgust': '🤢',
                'fear': '😨',
                'happy': '😊',
                'neutral': '😐',
                'sad': '😢',
                'surprise': '😲',
                'unknown': '❓'
            };

            const emoji = emotionEmojiMap[firstDetection.emotion] || '❓';
            document.getElementById('dominantEmotion').innerHTML = 
                `${emoji} ${this.capitalizeFirst(firstDetection.emotion)}`;
            
            // Update confidence
            document.getElementById('confidence').textContent = 
                Math.round(firstDetection.confidence * 100) + '%';

            // Update emotion bars
            this.displayEmotionBars(firstDetection.all_emotions);
        } else {
            document.getElementById('dominantEmotion').textContent = '-';
            document.getElementById('confidence').textContent = '0%';
            document.getElementById('emotionBars').innerHTML = '';
        }
    }

    displayEmotionBars(emotions) {
        const container = document.getElementById('emotionBars');
        
        if (!emotions || Object.keys(emotions).length === 0) {
            container.innerHTML = '';
            return;
        }

        // Sort emotions by value descending
        const sortedEmotions = Object.entries(emotions)
            .sort((a, b) => b[1] - a[1]);

        let html = '';
        for (const [emotion, confidence] of sortedEmotions) {
            const percentage = Math.round(confidence * 100);
            const emotionEmoji = this.getEmotionEmoji(emotion);
            
            html += `
                <div class="emotion-bar">
                    <div class="emotion-bar-label">
                        <span class="emotion-bar-name">
                            ${emotionEmoji} ${this.capitalizeFirst(emotion)}
                        </span>
                        <span class="emotion-bar-percentage">${percentage}%</span>
                    </div>
                    <div class="emotion-bar-container">
                        <div class="emotion-bar-fill" style="width: ${percentage}%"></div>
                    </div>
                </div>
            `;
        }

        container.innerHTML = html;
    }

    logDetection(data) {
        const logContent = document.getElementById('detectionLog');
        const timestamp = new Date().toLocaleTimeString('id-ID');
        
        let message = `<span time="${timestamp}">${timestamp}</span> - `;
        
        if (data.detections.length > 0) {
            const detection = data.detections[0];
            const emoji = this.getEmotionEmoji(detection.emotion);
            message += `${data.faces_count} wajah terdeteksi: ${emoji} ${this.capitalizeFirst(detection.emotion)} (${Math.round(detection.confidence * 100)}%)`;
        } else {
            message += 'Tidak ada wajah terdeteksi';
        }

        const logEntry = document.createElement('div');
        logEntry.className = 'log-entry';
        logEntry.innerHTML = message;

        // Add to top
        logContent.insertBefore(logEntry, logContent.firstChild);

        // Keep only last 20 entries
        while (logContent.children.length > 20) {
            logContent.removeChild(logContent.lastChild);
        }
    }

    updateStatus(text, status) {
        const statusBadge = document.getElementById('statusBadge');
        const statusDot = statusBadge.querySelector('.status-dot');
        
        statusBadge.innerHTML = `
            <span class="status-dot"></span>
            ${text}
        `;

        if (status === 'online') {
            statusDot.style.background = '#10b981';
        } else if (status === 'error' || status === 'offline') {
            statusDot.style.background = '#ef4444';
        } else {
            statusDot.style.background = '#f59e0b';
        }
    }

    clearResults() {
        document.getElementById('facesCount').textContent = '0';
        document.getElementById('dominantEmotion').textContent = '-';
        document.getElementById('confidence').textContent = '0%';
        document.getElementById('emotionBars').innerHTML = '';
    }

    getEmotionEmoji(emotion) {
        const emojiMap = {
            'angry': '😠',
            'disgust': '🤢',
            'fear': '😨',
            'happy': '😊',
            'neutral': '😐',
            'sad': '😢',
            'surprise': '😲',
            'unknown': '❓'
        };
        return emojiMap[emotion] || '❓';
    }

    capitalizeFirst(str) {
        return str.charAt(0).toUpperCase() + str.slice(1);
    }

    showNotification(message, type = 'info') {
        // Simple notification (can be replaced with toast library)
        alert(message);
    }
}

// Initialize when DOM is ready
document.addEventListener('DOMContentLoaded', () => {
    const detector = new EmotionDetector();
    console.log('Emotion Detection System initialized');
});
