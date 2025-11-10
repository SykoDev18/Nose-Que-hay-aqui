import cv2
import mediapipe as mp

# Inicializar MediaPipe Pose
mp_pose = mp.solutions.pose
mp_drawing = mp.solutions.drawing_utils
pose = mp_pose.Pose(static_image_mode=False, model_complexity=1)

# Captura de video
cap = cv2.VideoCapture(0)

if not cap.isOpened():
    print("Error: No se pudo acceder a la cámara.")
    exit()

# Definir los puntos clave por pie
foot_connections = {
    "LEFT": [
        mp_pose.PoseLandmark.LEFT_ANKLE,
        mp_pose.PoseLandmark.LEFT_HEEL,
        mp_pose.PoseLandmark.LEFT_FOOT_INDEX
    ],
    "RIGHT": [
        mp_pose.PoseLandmark.RIGHT_ANKLE,
        mp_pose.PoseLandmark.RIGHT_HEEL,
        mp_pose.PoseLandmark.RIGHT_FOOT_INDEX
    ]
}

try:
    while True:
        ret, frame = cap.read()
        if not ret:
            break

        frame = cv2.flip(frame, 1)
        image_rgb = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)
        results = pose.process(image_rgb)
        image_bgr = cv2.cvtColor(image_rgb, cv2.COLOR_RGB2BGR)

        if results.pose_landmarks:
            h, w, _ = image_bgr.shape

            # Dibujar los puntos y líneas por cada pie
            for side, points in foot_connections.items():
                coords = []
                for lm_id in points:
                    lm = results.pose_landmarks.landmark[lm_id]
                    x, y = int(lm.x * w), int(lm.y * h)
                    coords.append((x, y))
                    cv2.circle(image_bgr, (x, y), 8, (0, 0, 255), -1)
                    cv2.putText(image_bgr, lm_id.name.split("_")[-1], (x + 5, y - 10),
                                cv2.FONT_HERSHEY_SIMPLEX, 0.5, (255, 255, 255), 1)

                # Dibujar líneas entre los 3 puntos
                if len(coords) == 3:
                    cv2.line(image_bgr, coords[0], coords[1], (0, 255, 0), 2)  # Tobillo - Talón
                    cv2.line(image_bgr, coords[0], coords[2], (0, 255, 0), 2)  # Tobillo - Dedo
                    cv2.line(image_bgr, coords[1], coords[2], (0, 255, 0), 2)  # Talón - Dedo

            # (Opcional) Dibuja el cuerpo completo
            mp_drawing.draw_landmarks(
                image_bgr,
                results.pose_landmarks,
                mp_pose.POSE_CONNECTIONS,
                mp_drawing.DrawingSpec(color=(100, 100, 255), thickness=1, circle_radius=2),
                mp_drawing.DrawingSpec(color=(0, 255, 0), thickness=1)
            )

        # Mostrar imagen
        cv2.imshow("🦶 Detección Detallada de Pie - MediaPipe", image_bgr)

        if cv2.waitKey(1) & 0xFF == 27:
            break

finally:
    cap.release()
    pose.close()
    cv2.destroyAllWindows()