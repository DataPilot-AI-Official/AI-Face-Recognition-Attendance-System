# AI Face Recognition Attendance System

<p align="center">

**Intelligent Employee Attendance Management Using Artificial Intelligence**

Built with Python, OpenCV, YuNet, SFace and Streamlit.

</p>

---

## Project Overview

The AI Face Recognition Attendance System is an intelligent employee attendance management application that automates employee identification and attendance recording using facial recognition technology.

Employees can register their faces, check in and check out through a camera or uploaded photograph. The system compares facial features against registered employee records and stores attendance information automatically.

## Dashboard Preview

![AI Face Recognition Attendance Dashboard](screenshots/dashboard.png)

## Key Features

- **Employee Registration** – Register employees with their ID, name and face image.
- **AI Face Detection** – Detect faces using the YuNet model.
- **Face Recognition** – Identify registered employees using SFace.
- **Live Camera Capture** – Capture employee faces through a camera.
- **Image Upload** – Upload employee photographs for recognition.
- **Automatic Check-In** – Record employee arrival time.
- **Automatic Check-Out** – Record employee departure time.
- **Employee Directory** – View registered employees.
- **Attendance Records** – View stored attendance information.
- **Attendance Analytics** – Filter records by date and view attendance charts.
- **CSV Export** – Download attendance reports.

## Technology Stack

| Technology | Purpose |
|---|---|
| Python | Application development |
| OpenCV | Computer vision |
| YuNet | Face detection |
| SFace | Face recognition |
| NumPy | Numerical calculations |
| Pandas | Data processing |
| Streamlit | Web dashboard |
| SQLite | Database management |
| HTML / CSS | Dashboard styling |

## AI Models

### YuNet – Face Detection

YuNet identifies and locates human faces in input images.

### SFace – Face Recognition

SFace extracts numerical facial features and compares them with registered employee facial features.

The application uses cosine similarity to calculate the similarity between facial feature vectors.

**Current recognition threshold:** 0.60 (preliminary configuration; requires broader validation).

## System Workflow

1. Employee provides an image through the camera or image upload.
2. YuNet detects the face.
3. SFace extracts facial features.
4. The system compares the features with registered employee records.
5. The system accepts a match when its similarity score meets the configured threshold.
6. Employee attendance is recorded.
7. Attendance information is stored in SQLite.
8. The Streamlit dashboard displays attendance information.

## Project Structure

```text
AI_Face_Recognition_Attendance/
│
├── app.py
├── README.md
├── requirements.txt
├── .gitignore
│
├── models/
│   ├── face_detection_yunet.onnx
│   └── face_recognition_sface.onnx
│
├── screenshots/
│   ├── dashboard.png
│   └── architecture.png
│
└── src/
    ├── face_engine.py
    ├── employee_registry.py
    ├── attendance_manager.py
    ├── attendance_system.py
    ├── attendance.py
    └── face_recognition.py
```

## System Architecture

The following diagram illustrates the architecture and workflow of the AI Face Recognition Attendance System.

![System Architecture](screenshots/architecture.png)

## Installation and Setup

### 1. Clone the repository

```bash
git clone https://github.com/gayathpathirana/AI-Face-Recognition-Attendance-System.git
```

### 2. Navigate to the project directory

```bash
cd AI-Face-Recognition-Attendance-System
```

### 3. Create a virtual environment

```bash
python3 -m venv venv
```

### 4. Activate the virtual environment

```bash
source venv/bin/activate
```

### 5. Install dependencies

```bash
python -m pip install -r requirements.txt
```

### 6. Run the application

```bash
streamlit run app.py
```

Open the local URL displayed in the terminal.

## Database

The application uses SQLite to store employee information, facial feature data and attendance records.

The database is maintained locally and is excluded from the public GitHub repository to protect employee information.

## Testing

Initial testing was performed using registered and un