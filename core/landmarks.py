import mediapipe as mp
import cv2

class FaceMeshWrapper:
    def __init__(self, max_faces=1):
        self.mp_face_mesh = mp.solutions.face_mesh
        self.mesh = self.mp_face_mesh.FaceMesh(
            max_num_faces=max_faces,
            refine_landmarks=True,  # perlu untuk pupil landmarks
            min_detection_confidence=0.5,
            min_tracking_confidence=0.5
        )

    def infer(self, bgr):
        rgb = cv2.cvtColor(bgr, cv2.COLOR_BGR2RGB)
        res = self.mesh.process(rgb)
        if not res.multi_face_landmarks:
            return None
        # kembalikan list (x,y) normalisasi ke pixel
        h, w = bgr.shape[:2]
        pts = [(int(l.x*w), int(l.y*h)) for l in res.multi_face_landmarks[0].landmark]
        return pts

