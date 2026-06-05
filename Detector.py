from scipy.spatial import distance
from imutils import face_utils
from playsound import playsound
import imutils
import dlib
import cv2
import threading

# Eye Aspect Ratio Function
def eye_aspect_ratio(eye):

    A = distance.euclidean(eye[1], eye[5])
    B = distance.euclidean(eye[2], eye[4])
    C = distance.euclidean(eye[0], eye[3])

    ear = (A + B) / (2.0 * C)

    return ear

# Alarm Function
def sound_alarm():

    playsound("alarm.wav")

# Thresholds
EAR_THRESHOLD = 0.25
CONSEC_FRAMES = 20

counter = 0
alarm_on = False

# Load Face Detector
detector = dlib.get_frontal_face_detector()

# Load Facial Landmark Predictor
predictor = dlib.shape_predictor(
    "shape_predictor_68_face_landmarks.dat"
)

# Get Eye Landmark Indexes
(lStart, lEnd) = face_utils.FACIAL_LANDMARKS_IDXS["left_eye"]
(rStart, rEnd) = face_utils.FACIAL_LANDMARKS_IDXS["right_eye"]

# Webcam
cap = cv2.VideoCapture(0)

while True:

    ret, frame = cap.read()

    if not ret:
        break

    frame = imutils.resize(frame, width=700)

    gray = cv2.cvtColor(
        frame,
        cv2.COLOR_BGR2GRAY
    )

    # Detect Faces
    faces = detector(gray, 0)

    for face in faces:

        shape = predictor(
            gray,
            face
        )

        shape = face_utils.shape_to_np(
            shape
        )

        leftEye = shape[
            lStart:lEnd
        ]

        rightEye = shape[
            rStart:rEnd
        ]

        leftEAR = eye_aspect_ratio(
            leftEye
        )

        rightEAR = eye_aspect_ratio(
            rightEye
        )

        ear = (
            leftEAR + rightEAR
        ) / 2.0

        # Draw Eye Contours
        leftHull = cv2.convexHull(
            leftEye
        )

        rightHull = cv2.convexHull(
            rightEye
        )

        cv2.drawContours(
            frame,
            [leftHull],
            -1,
            (0,255,0),
            1
        )

        cv2.drawContours(
            frame,
            [rightHull],
            -1,
            (0,255,0),
            1
        )

        # Drowsiness Detection
        if ear < EAR_THRESHOLD:

            counter += 1

            if counter >= CONSEC_FRAMES:

                cv2.putText(
                    frame,
                    "DROWSINESS ALERT!",
                    (150,100),
                    cv2.FONT_HERSHEY_SIMPLEX,
                    1,
                    (0,0,255),
                    3
                )

                if not alarm_on:

                    alarm_on = True

                    threading.Thread(
                        target=sound_alarm
                    ).start()

        else:

            counter = 0
            alarm_on = False

        # Display EAR
        cv2.putText(
            frame,
            f"EAR: {ear:.2f}",
            (20,40),
            cv2.FONT_HERSHEY_SIMPLEX,
            0.8,
            (255,0,0),
            2
        )

    cv2.imshow(
        "Drowsiness Detection System",
        frame
    )

    key = cv2.waitKey(1)

    if key == 27:  # ESC Key
        break

cap.release()
cv2.destroyAllWindows()
