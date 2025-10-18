import cv2, yaml, time
from core.capture import open_dev_cam
from core.landmarks import FaceMeshWrapper
from core.features import eye_aspect_ratio, pupil_ratio_x
from core.decisions import DecisionMaker

thr = yaml.safe_load(open("config/thresholds.yaml"))
vid = yaml.safe_load(open("config/video.yaml"))["dev"]

cap = open_dev_cam(vid["source"], vid["width"], vid["height"], vid["fps"])
fm = FaceMeshWrapper()
dm = DecisionMaker(thr)

t0 = time.time(); frames = 0
while True:
    ok, frame = cap.read()
    if not ok: break
    pts = fm.infer(frame)
    if pts:
        ear = eye_aspect_ratio(pts)
        pr = pupil_ratio_x(pts)
        cmd = dm.step(ear, pr)
        cv2.putText(frame, f"EAR={ear:.3f} PR={pr:.3f} CMD={cmd}", (10,30),
                    cv2.FONT_HERSHEY_SIMPLEX, 0.7, (0,255,0), 2)
    cv2.imshow("eye-gesture-dev", frame)
    if cv2.waitKey(1) & 0xFF == 27: break
    frames += 1
cap.release(); cv2.destroyAllWindows()
print("FPS ~", frames / (time.time() - t0))

