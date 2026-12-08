# PostureSync
Computer vision-based posture rehabilitation system

PostureSync watches your sitting posture through a webcam and tells you in real time when you are hunching. This repository currently contains the computer vision part: camera input and posture detection. Haptic feedback (Arduino vibration motor) and a progress dashboard are planned.

Built for the Basic Multidisciplinary Project (BACSE191) at VIT, as a first-year team project.

Problem:-

Long hours at a computer lead to hunching, which can build into chronic neck and back strain. Passive posture braces give no feedback or data, and few tools track posture progress over time. PostureSync aims to be a low-cost, privacy-friendly alternative: it processes video locally and only needs a standard webcam.

How it works:-
The webcam captures a side view of the user.
MediaPipe Pose finds body landmarks in each frame.
The script computes the angle formed by the ear, shoulder and hip. The angle is close to 180 degrees when sitting upright and gets smaller as the head and shoulders move forward.
The user presses C while sitting upright to set a personal baseline.
If the smoothed angle falls more than a set number of degrees below the baseline, the posture is flagged as bad.

Requirements:-

1. Python 3.9 to 3.12 (MediaPipe may not install on newer versions)
2. A webcam

Packages: opencv-python, mediapipe, numpy (and pyserial for the planned Arduino link)

Installation:-
```
bash
git clone https://github.com/PookiePaaji047/PostureSync.git
cd PostureSync

python3 -m venv venv
source venv/bin/activate        # Windows: venv\Scripts\activate

pip install opencv-python mediapipe numpy pyserial
```
Usage:-
```
bash
python posture_detect.py
```
1. Place the webcam to your side, at about shoulder height, 1.5 to 2 m away, in good light.
2. Sit upright and press C to calibrate.
3. The window shows Good posture (green) or BAD posture (red) along with the current angle and your baseline.
4. Press Q to quit.

Configuration:-

Two constants at the top of posture_detect.py control behaviour:

Constant	Default	Meaning:-
DROP_DEGREES	15	How far below the baseline the angle must fall to count as bad posture
SMOOTH_FRAMES	10	Number of frames averaged to steady the angle (higher is steadier but slower to react)

The default threshold is a starting guess. Clinically sensible values should come from the team's health science input.

Troubleshooting:-

No window / Qt platform plugin error on Linux (Wayland): run export QT_QPA_PLATFORM=xcb in the same terminal, then try again.
ModuleNotFoundError: cv2: the wrong Python environment is active. Activate your virtual environment and select it as the interpreter in your editor.
Camera does not open: close other apps using the webcam, or try cv2.VideoCapture(1) instead of 0.
Angle jumps around: improve lighting, wear fitted clothing, and make sure the camera sees your whole side profile.

Limitations:-

1. Works from a side view only. From the front, the angle barely changes when hunching.
2. A single angle cannot separate head-forward posture from trunk lean.
3. MediaPipe estimates joints that are hidden from the camera, which can reduce accuracy.
4. This is a feedback aid for posture awareness, not a medical device or a diagnosis.

Roadmap:-

[x] Webcam capture and pose landmark detection
[x] Ear-shoulder-hip angle with calibration and smoothing
[ ] Alert only when bad posture lasts several seconds
[ ] Arduino link: vibration motor feedback over USB serial
[ ] Event logging and a local progress dashboard
[ ] Testing with volunteers and threshold tuning

1. The webcam captures a side view of the user.
2. MediaPipe Pose finds body landmarks in each frame.
3. The script computes the angle formed by the ear, shoulder and hip. The angle is close to 180 degrees when sitting upright and gets smaller as the head and shoulders move forward.
4. The user presses C while sitting upright to set a personal baseline.
5. If the smoothed angle falls more than a set number of degrees below the baseline, the posture is flagged as bad.
