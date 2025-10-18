from collections import deque

class DecisionMaker:
    def __init__(self, cfg):
        self.ear_thr = cfg["ear_thr"]
        self.pl = cfg["pupil_left_max"]
        self.pr = cfg["pupil_right_min"]
        self.debounce = cfg["debounce_frames"]
        self.deadzone = cfg.get("deadzone", 0.0)
        self.buf = deque(maxlen=self.debounce)
        self.last = "IDLE"

    def _classify(self, ear, pratio):
        if ear < self.ear_thr:
            return "STOP"
        # deadzone di sekitar batas
        if abs(pratio - self.pl) < self.deadzone or abs(pratio - self.pr) < self.deadzone:
            return self.last
        if pratio < self.pl:
            return "LEFT"
        if pratio > self.pr:
            return "RIGHT"
        return "FORWARD"

    def step(self, ear, pratio):
        c = self._classify(ear, pratio)
        self.buf.append(c)
        if len(self.buf) == self.debounce and len(set(self.buf)) == 1:
            self.last = c
        return self.last

