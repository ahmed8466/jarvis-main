import cv2
import numpy as np
from PIL import Image
from config import CAMERA_SETTINGS
import threading
import time

class VisionSystem:
    def __init__(self):
        self.camera = None
        self.is_active = False
        self.current_frame = None
        self.capture_thread = None
        self.lock = threading.Lock()
    
    def start_camera(self, camera_index=0):
        if self.is_active:
            return True
        
        try:
            self.camera = cv2.VideoCapture(camera_index)
            
            if not self.camera.isOpened():
                print("Failed to open camera")
                return False
            
            width, height = CAMERA_SETTINGS['resolution']
            self.camera.set(cv2.CAP_PROP_FRAME_WIDTH, width)
            self.camera.set(cv2.CAP_PROP_FRAME_HEIGHT, height)
            self.camera.set(cv2.CAP_PROP_FPS, CAMERA_SETTINGS['fps'])
            
            self.is_active = True
            self.capture_thread = threading.Thread(target=self._capture_loop, daemon=True)
            self.capture_thread.start()
            
            print("Camera started successfully")
            return True
        except Exception as e:
            print(f"Error starting camera: {e}")
            return False
    
    def stop_camera(self):
        self.is_active = False
        if self.capture_thread:
            self.capture_thread.join(timeout=2)
        
        if self.camera:
            self.camera.release()
            self.camera = None
        
        print("Camera stopped")
    
    def _capture_loop(self):
        while self.is_active:
            if self.camera and self.camera.isOpened():
                ret, frame = self.camera.read()
                if ret:
                    with self.lock:
                        self.current_frame = frame
            time.sleep(0.033)
    
    def get_current_frame(self):
        with self.lock:
            if self.current_frame is not None:
                return self.current_frame.copy()
        return None
    
    def capture_image(self):
        frame = self.get_current_frame()
        if frame is None:
            if not self.is_active:
                self.start_camera()
                time.sleep(1)
                frame = self.get_current_frame()
            
            if frame is None:
                return None
        
        rgb_frame = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)
        pil_image = Image.fromarray(rgb_frame)
        return pil_image
    
    def save_image(self, filename="capture.jpg"):
        image = self.capture_image()
        if image:
            image.save(filename)
            print(f"Image saved as {filename}")
            return filename
        return None
    
    def show_preview(self, duration=5):
        if not self.is_active:
            self.start_camera()
            time.sleep(0.5)
        
        start_time = time.time()
        while time.time() - start_time < duration:
            frame = self.get_current_frame()
            if frame is not None:
                cv2.imshow('Camera Preview', frame)
                if cv2.waitKey(1) & 0xFF == ord('q'):
                    break
        
        cv2.destroyAllWindows()
    
    def detect_faces(self, image=None):
        if image is None:
            frame = self.get_current_frame()
            if frame is None:
                return []
        else:
            frame = np.array(image)
            if len(frame.shape) == 3 and frame.shape[2] == 3:
                frame = cv2.cvtColor(frame, cv2.COLOR_RGB2BGR)
        
        gray = cv2.cvtColor(frame, cv2.COLOR_BGR2GRAY)
        
        face_cascade = cv2.CascadeClassifier(
            cv2.data.haarcascades + 'haarcascade_frontalface_default.xml'
        )
        
        faces = face_cascade.detectMultiScale(
            gray,
            scaleFactor=1.1,
            minNeighbors=5,
            minSize=(30, 30)
        )
        
        return faces
    
    def __del__(self):
        self.stop_camera()
