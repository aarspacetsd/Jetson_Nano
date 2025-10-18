import math

# Indeks FaceMesh (mata kiri contoh): 33/133 (inner/outer), 159 & 145 (atas/bawah)
LEFT_EYE = dict(inner=33, outer=133, up=159, down=145)
PUPIL_L = 468  # pupil kiri (butuh refine_landmarks=True)

def dist(a, b):
    return math.hypot(a[0]-b[0], a[1]-b[1])

def eye_aspect_ratio(pts, eye=LEFT_EYE):
    v = dist(pts[eye["up"]], pts[eye["down"]])
    h = dist(pts[eye["inner"]], pts[eye["outer"]])
    return (v / (h + 1e-6))

def pupil_ratio_x(pts, eye=LEFT_EYE, pupil=PUPIL_L):
    x_in = pts[eye["inner"]][0]; x_out = pts[eye["outer"]][0]
    x_p = pts[pupil][0]
    return (x_p - x_in) / ( (x_out - x_in) + 1e-6 )

