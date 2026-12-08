#import modules

import math
from collections import deque

import cv2
import mediapipe as mp
import numpy as np

DROP_DEGREES=7
SMOOTH_FRAMES=10

#mediapipe shortcuts

pose_mod = mp.solutions.pose
L = pose_mod.PoseLandmark
draw = mp.solutions.drawing_utils

#angle calculation function

def angle_at(a, b, c):
    ba = np.array(a) - np.array(b)
    bc = np.array(c) - np.array(b)
    cos = np.dot(ba, bc) / (np.linalg.norm(ba) * np.linalg.norm(bc) + 1e-9)
    return math.degrees(math.acos(np.clip(cos, -1.0, 1.0)))

#state variables

baseline = None
recent = deque(maxlen=SMOOTH_FRAMES)

#camera-mediapipe setup

cap = cv2.VideoCapture(0)
with pose_mod.Pose(min_detection_confidence=0.5, min_tracking_confidence=0.5) as pose:
    while True:
        ok, frame = cap.read() #Reading a frame from camera
        if not ok:
            break
        h, w = frame.shape[:2]
        
        
        result = pose.process(cv2.cvtColor(frame, cv2.COLOR_BGR2RGB))
        ang = None
        text, color = "No person found", (0, 0, 255)
 
        if result.pose_landmarks:
            lm = result.pose_landmarks.landmark
 
            # use whichever side of the body faces the camera
            side = "LEFT" if lm[L.LEFT_SHOULDER].visibility >= lm[L.RIGHT_SHOULDER].visibility else "RIGHT"
 
            # landmarks are 0-1, so multiply by width/height to get pixels
            pts = []
            for name in ("EAR", "SHOULDER", "HIP"):
                p = lm[getattr(L, f"{side}_{name}")]
                pts.append((p.x * w, p.y * h))
 
            recent.append(angle_at(*pts))
            ang = sum(recent) / len(recent)
            draw.draw_landmarks(frame, result.pose_landmarks, pose_mod.POSE_CONNECTIONS)
 
            if baseline is None:
                text, color = f"Angle {ang:.0f} - sit upright, press C", (0, 255, 255)
            elif ang < baseline - DROP_DEGREES:
                text, color = f"BAD posture  ({ang:.0f} / baseline {baseline:.0f})", (0, 0, 255)
            else:
                text, color = f"Good posture ({ang:.0f} / baseline {baseline:.0f})", (0, 200, 0)
 
        cv2.putText(frame, text, (10, 30), cv2.FONT_HERSHEY_SIMPLEX, 0.8, color, 2)
        cv2.imshow("PostureSync", frame)
 
        key = cv2.waitKey(1) & 0xFF
        if key == ord("c") and ang is not None:
            baseline = ang
        elif key == ord("q"):
            break
 
cap.release()
cv2.destroyAllWindows()