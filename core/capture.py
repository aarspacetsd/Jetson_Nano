import cv2

def open_dev_cam(src=0, width=640, height=480, fps=30):
    cap = cv2.VideoCapture(src)
    cap.set(cv2.CAP_PROP_FRAME_WIDTH, width)
    cap.set(cv2.CAP_PROP_FRAME_HEIGHT, height)
    cap.set(cv2.CAP_PROP_FPS, fps)
    return cap

def open_gst(pipeline):
    return cv2.VideoCapture(pipeline, cv2.CAP_GSTREAMER)


