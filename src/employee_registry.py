
import sqlite3
import json
import numpy as np

from src.face_engine import extract_face_features


# Database location
DATABASE = "attendance/company.db"

# Minimum similarity required to recognise an employee
SIMILARITY_THRESHOLD = 0.60


# Create the employee database table
def create_database():

    connection = sqlite3.connect(DATABASE)

    try:
        connection.execute("""
            CREATE TABLE IF NOT EXISTS employees (
                employee_id TEXT PRIMARY KEY,
                employee_name TEXT NOT NULL,
                face_features TEXT NOT NULL
            )
        """)

        connection.commit()

    finally:
        connection.close()


# Extract and validate facial features
def get_valid_features(image_path):

    features = extract_face_features(image_path)

    # Convert facial features into a numerical array
    features = np.asarray(features, dtype=np.float32).flatten()

    if features.size == 0:
        raise ValueError("Invalid facial features.")

    if not np.all(np.isfinite(features)):
        raise ValueError("Facial features contain invalid values.")

    if np.linalg.norm(features) == 0:
        raise ValueError("Facial feature vector is empty.")

    return features


# Register a new company employee
def register_employee(employee_id, employee_name, image_path):

    employee_id = employee_id.strip()
    employee_name = employee_name.strip()

    if not employee_id or not employee_name:
        raise ValueError("Employee ID and name are required.")

    # Extract facial features from the employee image
    features = get_valid_features(image_path)

    connection = sqlite3.connect(DATABASE)

    try:
        connection.execute("""
            INSERT INTO employees
            (employee_id, employee_name, face_features)
            VALUES (?, ?, ?)
        """, (
            employee_id,
            employee_name,
            json.dumps(features.tolist())
        ))

        connection.commit()

        return "Employee registered successfully!"

    except sqlite3.IntegrityError:
        return "Employee ID already exists. Please use another ID."

    finally:
        connection.close()


# Calculate similarity between two facial feature vectors
def calculate_similarity(first_features, second_features):

    first_features = np.asarray(first_features, dtype=np.float32).flatten()
    second_features = np.asarray(second_features, dtype=np.float32).flatten()

    if first_features.shape != second_features.shape:
        raise ValueError("Facial feature dimensions do not match.")

    first_norm = np.linalg.norm(first_features)
    second_norm = np.linalg.norm(second_features)

    if first_norm == 0 or second_norm == 0:
        raise ValueError("Invalid facial feature vector.")

    # Calculate cosine similarity
    similarity = np.dot(first_features, second_features) / (
        first_norm * second_norm
    )

    return float(similarity)


# Recognise an employee using facial features
def recognize_employee(image_path):

    new_features = get_valid_features(image_path)

    connection = sqlite3.connect(DATABASE)

    try:
        employees = connection.execute("""
            SELECT employee_id, employee_name, face_features
            FROM employees
        """).fetchall()

        if not employees:
            return None

        best_match = None
        highest_score = -1.0

        # Compare the captured face with registered employees
        for employee_id, name, saved_features in employees:

            saved = np.asarray(
                json.loads(saved_features),
                dtype=np.float32
            )

            score = calculate_similarity(new_features, saved)

            if score > highest_score:
                highest_score = score
                best_match = (employee_id, name)

        # Accept only matches above the threshold
        if best_match is not None and highest_score >= SIMILARITY_THRESHOLD:

            return {
                "employee_id": best_match[0],
                "employee_name": best_match[1],
                "confidence": highest_score
            }

        return None

    finally:
        connection.close()


# Retrieve all registered employees
def get_all_employees():

    connection = sqlite3.connect(DATABASE)

    try:
        employees = connection.execute("""
            SELECT employee_id, employee_name
            FROM employees
            ORDER BY employee_id
        """).fetchall()

        return employees

    finally:
        connection.close()


# Create the database when this module loads
create_database()
