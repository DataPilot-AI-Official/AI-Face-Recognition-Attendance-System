
import cv2
import numpy as np


# --------------------------------------------------
# 1. LOAD PRE-TRAINED AI MODELS
# --------------------------------------------------

# Load the YuNet face detection model
detector = cv2.FaceDetectorYN_create(
    "models/face_detection_yunet.onnx",
    "",
    (320, 320),
    0.6,
    0.3,
    5000
)

# Load the SFace face recognition model
recognizer = cv2.FaceRecognizerSF_create(
    "models/face_recognition_sface.onnx",
    ""
)


# --------------------------------------------------
# 2. LOAD AND PREPARE AN IMAGE
# --------------------------------------------------

def load_image(image_path):

    # Read the image without losing transparency information
    image = cv2.imread(
        image_path,
        cv2.IMREAD_UNCHANGED
    )

    if image is None:
        raise ValueError("Could not load the image.")

    # Convert transparent PNG images into normal BGR images
    if len(image.shape) == 2:

        image = cv2.cvtColor(
            image,
            cv2.COLOR_GRAY2BGR
        )

    elif image.shape[2] == 4:

        image = cv2.cvtColor(
            image,
            cv2.COLOR_BGRA2BGR
        )

    # Ensure the image uses three colour channels
    elif image.shape[2] != 3:

        raise ValueError("Unsupported image format.")

    return image


# --------------------------------------------------
# 3. DETECT FACES
# --------------------------------------------------

def detect_faces(image_path):

    # Load the image in the correct format
    image = load_image(image_path)

    # Get image dimensions
    height, width = image.shape[:2]

    # Set the detector size to match the image
    detector.setInputSize((width, height))

    # Run face detection
    _, faces = detector.detect(image)

    # Check whether a face was detected
    if faces is None or len(faces) == 0:

        raise ValueError("No face detected.")

    return image, faces


# --------------------------------------------------
# 4. EXTRACT FACIAL FEATURES
# --------------------------------------------------

def extract_face_features(image_path):

    # Detect faces in the image
    image, faces = detect_faces(image_path)

    # Use the largest detected face
    face = max(
        faces,
        key=lambda item: item[2] * item[3]
    )

    # Align and crop the face
    aligned_face = recognizer.alignCrop(
        image,
        face
    )

    # Extract numerical facial features
    features = recognizer.feature(
        aligned_face
    )

    return features


# --------------------------------------------------
# 5. DRAW FACE DETECTION RESULTS
# --------------------------------------------------

def draw_detected_faces(image_path):

    # Load and detect faces
    image, faces = detect_faces(image_path)

    # Draw a rectangle around each detected face
    for face in faces:

        x, y, width, height = face[:4].astype(int)

        cv2.rectangle(
            image,
            (x, y),
            (x + width, y + height),
            (0, 255, 0),
            3
        )

    return image
