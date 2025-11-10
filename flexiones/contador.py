import cv2
import mediapipe as mp

mp_drawing = mp.solutions.drawing_utils
mp_pose = mp.solutions.pose
cap = cv2.VideoCapture(0)

contador = 0
arriba = False #variable de control

def get_y(landmarks, part):
    return landmarks[mp_pose.PoseLandmark[part]].y

def get_styles(up):
    if up:
        return( "SUBEE!!!", (0, 0, 255),
               mp_drawing.DrawingSpec(color=(0, 0, 255), thickness=3, circle_radius=7),
                mp_drawing.DrawingSpec(color=(0, 0, 255), thickness=5, circle_radius=0) )
    else:
        return( "Movimiento correcto", (0, 255, 0),
               mp_drawing.DrawingSpec(color=(0, 255, 0), thickness=3, circle_radius=7),
                mp_drawing.DrawingSpec(color=(0, 255, 0), thickness=5, circle_radius=0) )


with mp_pose.Pose (
    min_detection_confidence=0.7,
    min_tracking_confidence=0.7,
) as pose:
    while cap.isOpened():
        ret, frame = cap.read()
        if not ret:
            print("Ignoring empty camera frame.")
            break

        frame = cv2.resize(frame, (640, 480))
        frame = cv2.flip(frame, 1)
        rgb = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)
        results = pose.process(rgb)
        frame = cv2.cvtColor(rgb, cv2.COLOR_RGB2BGR)

        if results.pose_landmarks:
            mp_drawing.draw_landmarks(
                frame,
                results.pose_landmarks,
                mp_pose.POSE_CONNECTIONS,
            )

        cv2.imshow('Landmarks', frame)
        if cv2.waitKey(5) & 0xFF == ord('q'):
            break

    cap.release()
    cv2.destroyAllWindows()