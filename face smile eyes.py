import cv2

# -----------------------------
# Load Haar Cascade classifiers
# -----------------------------

face_cascade = cv2.CascadeClassifier(
    cv2.data.haarcascades + "haarcascade_frontalface_default.xml"
)

eye_cascade = cv2.CascadeClassifier(
    cv2.data.haarcascades + "haarcascade_eye.xml"
)

smile_cascade = cv2.CascadeClassifier(
    cv2.data.haarcascades + "haarcascade_smile.xml"
)

# Check classifiers
if face_cascade.empty():
    print("Face cascade not loaded!")
    exit()

if eye_cascade.empty():
    print("Eye cascade not loaded!")
    exit()

if smile_cascade.empty():
    print("Smile cascade not loaded!")
    exit()

# -----------------------------
# Start webcam
# -----------------------------

cap = cv2.VideoCapture(0)

if not cap.isOpened():
    print("Could not open webcam!")
    exit()

while True:

    ret, frame = cap.read()

    if not ret:
        print("Could not read webcam!")
        break

    # Convert to grayscale
    gray = cv2.cvtColor(frame, cv2.COLOR_BGR2GRAY)

    # -----------------------------
    # Face detection
    # -----------------------------

    faces = face_cascade.detectMultiScale(
        gray,
        scaleFactor=1.1,
        minNeighbors=5,
        minSize=(80, 80)
    )

    for (x, y, w, h) in faces:

        # Face rectangle
        cv2.rectangle(
            frame,
            (x, y),
            (x + w, y + h),
            (255, 0, 0),
            2
        )

        cv2.putText(
            frame,
            "FACE",
            (x, y - 10),
            cv2.FONT_HERSHEY_SIMPLEX,
            0.7,
            (255, 0, 0),
            2
        )

        # Region containing the face
        roi_gray = gray[y:y+h, x:x+w]

        # -----------------------------
        # Eye detection
        # -----------------------------

        eyes = eye_cascade.detectMultiScale(
            roi_gray,
            scaleFactor=1.1,
            minNeighbors=8,
            minSize=(20, 20)
        )

        for (ex, ey, ew, eh) in eyes:

            cv2.rectangle(
                frame,
                (x + ex, y + ey),
                (x + ex + ew, y + ey + eh),
                (0, 255, 0),
                2
            )

            cv2.putText(
                frame,
                "EYE",
                (x + ex, y + ey - 5),
                cv2.FONT_HERSHEY_SIMPLEX,
                0.5,
                (0, 255, 0),
                1
            )

        # -----------------------------
        # Smile detection
        # -----------------------------

        smiles = smile_cascade.detectMultiScale(
            roi_gray,
            scaleFactor=1.7,
            minNeighbors=20,
            minSize=(40, 20)
        )

        for (sx, sy, sw, sh) in smiles:

            cv2.rectangle(
                frame,
                (x + sx, y + sy),
                (x + sx + sw, y + sy + sh),
                (0, 0, 255),
                2
            )

            cv2.putText(
                frame,
                "SMILE",
                (x + sx, y + sy - 5),
                cv2.FONT_HERSHEY_SIMPLEX,
                0.6,
                (0, 0, 255),
                2
            )

    # Show webcam
    cv2.imshow("Face + Eye + Smile Detection", frame)

    # Press Q to quit
    if cv2.waitKey(1) & 0xFF == ord("q"):
        break

# -----------------------------
# Release resources
# -----------------------------

cap.release()
cv2.destroyAllWindows()