# apps/run_nano.py
import cv2, yaml, time

try:
    from core.landmarks import FaceMeshWrapper
    USE_MP = True
except Exception as e:
    print("[WARN] MediaPipe unavailable, falling back to ONNX path:", e)
    USE_MP = False

from core.capture import open_gst
from core.features import eye_aspect_ratio, pupil_ratio_x
from core.decisions import DecisionMaker

thr = yaml.safe_load(open("config/thresholds.yaml"))
vid = yaml.safe_load(open("config/video.yaml"))["nano"]

cap = open_gst(vid["pipeline"])
dm = DecisionMaker(thr)

if USE_MP:
    fm = FaceMeshWrapper()
else:
    from trt_or_onnx.eye_landmarks import ONNXEye # siapkan nanti kalau diperlukan
    fm = ONNXEye()

t0 = time.time(); frames = 0
while True:
    ok, frame = cap.read()
    if not ok: break
    pts = fm.infer(frame)  # harus kembalikan list koordinat indeks yang dipakai features.py
    if pts:
        ear = eye_aspect_ratio(pts)
        pr  = pupil_ratio_x(pts)
        _   = dm.step(ear, pr)
    frames += 1

print("FPS ~", frames/(time.time()-t0))

