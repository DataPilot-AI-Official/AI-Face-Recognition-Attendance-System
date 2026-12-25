# Company AI Face Recognition Attendance System

## 1. Project Overview

The Company AI Face Recognition Attendance System is a Python-based application designed to manage employee attendance using artificial intelligence and facial recognition technology.

The system detects and recognises registered employee faces through a camera or uploaded image. After successful recognition, employees can record their check-in and check-out times automatically.

The application provides a web-based dashboard to manage employees, monitor attendance records, and view attendance analytics.

## 2. Main Objectives

- Automate employee attendance recording.
- Identify registered employees using facial recognition.
- Reduce manual attendance recording.
- Store employee and attendance information in a database.
- Provide an easy-to-use attendance management dashboard.
- Generate attendance reports and analytics.

## 3. Technologies Used

| Technology | Purpose |
|---|---|
| Python | Main programming language |
| OpenCV | Face detection and recognition |
| YuNet | Face detection model |
| SFace | Face recognition model |
| NumPy | Numerical calculations |
| Pandas | Attendance data processing |
| Streamlit | Web dashboard |
| SQLite | Database management |
| HTML and CSS | Dashboard styling |

## 4. Main System Features

### Employee Management
- Register new employees.
- Store employee IDs and names.
- Extract and store facial features.
- View registered employees.

### Face Recognition
- Capture employee images using a live camera.
- Upload employee photographs.
- Detect faces using YuNet.
- Extract facial features using SFace.
- Compare facial features with registered employees.
- Reject faces that do not meet the recognition threshold.

### Attendance Management
- Record employee check-in.
- Record employee check-out.
- Prevent duplicate daily check-ins.
- Prevent duplicate check-outs.
- Store attendance dates and times.

### Dashboard and Analytics
- View total registered employees.
- View today's attendance statistics.
- View employee attendance history.
- Filter attendance records by date.
- Display daily attendance charts.
- Download attendance reports as CSV files.

## 5. Project Structure

```text
AI_Face_Recognition_Attendance/
│
├── app.py
│
├── requirements.txt
│
├── README.md
│
├── models/
│   ├── face_detection_yunet.onnx
│   └── face_recognition_sface.onnx
│
├── src/
│   ├── face_engine.py
│   ├── employee_registry.py
│   ├── attendance_manager.py
│   └── attendance_system.py
│
├── dataset/
│
├── attendance/
│   └── company.db
│
└── venv/
```

## 6. System Architecture

The system follows this general workflow:

1. Employee provides a face image through the camera or image upload.
2. YuNet detects the face.
3. SFace extracts facial features.
4. The extracted features are compared with registered employee features.
5. The system identifies the employee if the similarity score meets the configured threshold.
6. The attendance module records the check-in or check-out.
7. Attendance information is stored in the SQLite database.
8. The Streamlit dashboard displays the attendance information.

## 7. Installation and Setup

### Requirements

- Python 3.12
- Visual Studio Code
- macOS, Windows, or another supported Python environment
- Internet connection for initial package installation
- Camera for live face capture

### Step 1: Clone the Repository

```bash
git clone YOUR_GITHUB_REPOSITORY_URL
```

### Step 2: Open the Project Folder

```bash
cd AI_Face_Recognition_Attendance
```

### Step 3: Create a Virtual Environment

```bash
python3 -m venv venv
```

### Step 4: Activate the Virtual Environment

For macOS or Linux:

```bash
source venv/bin/activate
```

For Windows:

```bash
venv\Scripts\activate
```

### Step 5: Install Dependencies

```bash
pip install -r requirements.txt
```

### Step 6: Add the AI Models

Place the following pretrained model files inside the `models` folder:

- `face_detection_yunet.onnx`
- `face_recognition_sface.onnx`

### Step 7: Run the Application

```bash
streamlit run app.py
```

### Step 8: Open the Dashboard

Open the following address in your web browser:

```text
http://localhost:8501
```

## 8. Database

The application uses SQLite to store employee and attendance information.

Database file:

```text
attendance/company.db
```

The employee table stores:

- Employee ID
- Employee name
- Facial feature data

The attendance table stores:

- Employee ID
- Employee name
- Check-in time
- Check-out time
- Attendance date

The database tables are created automatically when the relevant Python modules are loaded.

## 9. AI Face Recognition Models

### YuNet Face Detection

YuNet is used to locate faces in an input image.

### SFace Face Recognition

SFace extracts numerical facial features and compares them with registered employee facial features.

### Similarity Threshold

The current prototype uses a cosine similarity threshold of `0.60`.

A face must reach this threshold to be accepted as a recognised employee.

This is a preliminary configuration based on limited testing and is not a validated security threshold.

## 10. Testing

The following basic tests have been performed:

| Test | Expected Result |
|---|---|
| Register an employee | Employee details saved |
| Detect a face | Face detected successfully |
| Recognise a registered employee | Correct employee identified |
| Check-in | Attendance recorded |
| Duplicate check-in | Duplicate rejected |
| Check-out | Check-out time recorded |
| Unknown face | Face rejected in the tested example |
| Attendance history | Records displayed |
| CSV export | Attendance report downloaded |

## 11. Current Limitations

- The system requires further testing with multiple genuine employees.
- Face recognition accuracy can vary with lighting, camera quality, and facial pose.
- The current prototype does not include liveness detection or anti-spoofing.
- A photograph or screen image may potentially be used to deceive the recognition process.
- Biometric data requires additional security and privacy protections before real company deployment.

## 12. Future Improvements

- Implement facial liveness detection.
- Improve recognition accuracy through broader testing.
- Add administrator authentication and role-based access.
- Improve biometric data encryption and access control.
- Add employee profile management.
- Introduce advanced attendance reports.
- Add backup and recovery functionality.
- Develop a production-ready deployment environment.

## 13. Conclusion

The Company AI Face Recognition Attendance System demonstrates how artificial intelligence and computer vision can be used to automate employee attendance management.

By integrating YuNet, SFace, OpenCV, Python, SQLite, and Streamlit, the project provides a working prototype for employee registration, facial recognition, attendance recording, and attendance analytics.

The project demonstrates the practical application of AI-based facial recognition in an employee attendance management environment.

---

**Project:** Company AI Face Recognition Attendance System

**Version:** 1.0

**Status:** Academic Prototype