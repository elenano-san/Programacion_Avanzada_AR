import cv2

class CameraManager:
    def __init__(self, camera_index: int = 0):
        """Inicializa el administrador de cámara usando la cámara por defecto."""
        self.camera_index = camera_index
        self.capture = cv2.VideoCapture(self.camera_index)
        if not self.capture.isOpened():
            raise RuntimeError(f"No se pudo abrir la cámara {self.camera_index}")
    
    def get_frame(self):
        ret, frame = self.capture.read()
        return frame
    
    def release(self):
        self.capture.release()
        
    