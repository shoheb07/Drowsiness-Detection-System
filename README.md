# Drowsiness-Detection-System
The Drowsiness Detection System is a Computer Vision and AI project that monitors a person's eyes through a webcam and detects signs of drowsiness. If the eyes remain closed for a certain period, the system triggers an alarm to alert the user.

Drowsiness Detection System

Overview

Drowsiness Detection System is a computer vision application developed using Python, OpenCV, and dlib. The system continuously monitors eye movements through a webcam and detects signs of fatigue or drowsiness by analyzing the Eye Aspect Ratio (EAR).

When the eyes remain closed for a predefined duration, an alarm is triggered to alert the user.

---

Features

- Real-time face detection
- Eye tracking
- Drowsiness detection
- Alarm notification
- Webcam monitoring
- AI-based fatigue analysis

---

Technologies Used

- Python
- OpenCV
- dlib
- NumPy
- SciPy
- imutils

---

Installation

Install required libraries:

pip install opencv-python dlib imutils scipy numpy

Download:

- shape_predictor_68_face_landmarks.dat

Place it in the project directory.

---

Run Project

python drowsiness_detector.py

---

Working Principle

1. Capture webcam frames.
2. Detect face landmarks.
3. Extract eye coordinates.
4. Calculate Eye Aspect Ratio (EAR).
5. Detect prolonged eye closure.
6. Trigger alarm when drowsiness is detected.

---

Applications

- Driver monitoring systems
- Industrial safety
- Smart transportation
- Workplace fatigue detection
- Healthcare monitoring

---

Learning Outcomes

- Computer Vision
- Facial Landmark Detection
- Real-Time Video Processing
- OpenCV Programming
- AI-Based Monitoring Systems

---

Future Enhancements

- Yawn detection
- Mobile application support
- Head pose estimation
- Driver distraction detection
- Deep learning-based fatigue detection

---

Resume Description

Developed a Drowsiness Detection System using Python, OpenCV, and dlib to monitor eye movements and detect fatigue in real time. Implemented facial landmark detection and Eye Aspect Ratio (EAR) analysis to trigger alerts when signs of drowsiness were detected, improving safety and driver monitoring capabilities.

---

License

MIT License
