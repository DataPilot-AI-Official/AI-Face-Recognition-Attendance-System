
import streamlit as st
import pandas as pd
import sqlite3
import os
import tempfile

from datetime import date

from src.employee_registry import register_employee, get_all_employees
from src.attendance_system import employee_check_in, employee_check_out
from src.attendance_manager import get_attendance_records


# --------------------------------------------------
# 1. PAGE CONFIGURATION
# --------------------------------------------------

st.set_page_config(
    page_title="Company AI Attendance",
    page_icon="👤",
    layout="wide"
)

DATABASE = "attendance/company.db"


# --------------------------------------------------
# 2. DASHBOARD DESIGN
# --------------------------------------------------

st.markdown("""
<style>
.stApp {
    background-color: #0b1120;
    color: white;
}

[data-testid="stSidebar"] {
    background-color: #111c33;
}

.main-title {
    color: #60a5fa;
    font-size: 34px;
    font-weight: 800;
}

.subtitle {
    color: #94a3b8;
    font-size: 15px;
}

.stat-card {
    background-color: #17243d;
    border: 1px solid #263b5e;
    padding: 22px;
    border-radius: 14px;
    min-height: 110px;
}

.stat-label {
    color: #94a3b8;
    font-size: 13px;
}

.stat-value {
    color: #60a5fa;
    font-size: 30px;
    font-weight: bold;
}
</style>
""", unsafe_allow_html=True)


# --------------------------------------------------
# 3. DATABASE AND HELPER FUNCTIONS
# --------------------------------------------------

# Count all registered employees
def get_employee_count():

    connection = sqlite3.connect(DATABASE)

    try:
        result = connection.execute(
            "SELECT COUNT(*) FROM employees"
        ).fetchone()

        return result[0]

    finally:
        connection.close()


# Calculate today's attendance statistics
def get_dashboard_statistics():

    records = get_attendance_records()

    today = date.today().strftime("%Y-%m-%d")

    today_records = [
        record for record in records
        if record[4] == today
    ]

    total = len(today_records)

    checked_in = sum(
        1 for record in today_records
        if record[2] is not None
    )

    checked_out = sum(
        1 for record in today_records
        if record[3] is not None
    )

    return total, checked_in, checked_out


# Convert attendance records into a table
def create_attendance_dataframe(records):

    return pd.DataFrame(
        records,
        columns=[
            "Employee ID",
            "Employee Name",
            "Check-In",
            "Check-Out",
            "Date"
        ]
    )


# Save a captured or uploaded image temporarily
def save_temporary_image(image):

    with tempfile.NamedTemporaryFile(
        delete=False,
        suffix=".jpg"
    ) as file:

        file.write(image.getbuffer())

        return file.name


# --------------------------------------------------
# 4. CAMERA AND UPLOAD INPUT
# --------------------------------------------------

def employee_image_input(key):

    st.write("Choose how to provide the employee face image.")

    input_method = st.radio(
        "Image Method",
        ["Live Camera", "Upload Image"],
        horizontal=True,
        key=f"{key}_method"
    )

    if input_method == "Live Camera":

        st.info("Look directly at the camera.")

        image = st.camera_input(
            "Capture Employee Face",
            key=f"{key}_camera"
        )

    else:

        image = st.file_uploader(
            "Upload Employee Face Image",
            type=["jpg", "jpeg", "png"],
            key=f"{key}_upload"
        )

    return image


# --------------------------------------------------
# 5. DASHBOARD HEADER
# --------------------------------------------------

st.markdown(
    '<div class="main-title">COMPANY AI ATTENDANCE</div>',
    unsafe_allow_html=True
)

st.markdown(
    '<div class="subtitle">'
    'Intelligent Employee Attendance Management System'
    '</div>',
    unsafe_allow_html=True
)

st.divider()


# --------------------------------------------------
# 6. SIDEBAR NAVIGATION
# --------------------------------------------------

st.sidebar.title("COMPANY PORTAL")

st.sidebar.caption("AI Attendance Management")

menu = st.sidebar.radio(
    "NAVIGATION",
    [
        "Dashboard",
        "Employee Directory",
        "Register Employee",
        "Employee Check-In",
        "Employee Check-Out",
        "Attendance Records",
        "Attendance Analytics"
    ]
)

st.sidebar.divider()

st.sidebar.caption(
    "Face Recognition System | Version 1.0"
)


# --------------------------------------------------
# 7. DASHBOARD HOME PAGE
# --------------------------------------------------

if menu == "Dashboard":

    st.header("Dashboard Overview")

    total_employees = get_employee_count()

    total_today, checked_in, checked_out = (
        get_dashboard_statistics()
    )

    col1, col2, col3, col4 = st.columns(4)

    with col1:
        st.markdown(f"""
        <div class="stat-card">
            <div class="stat-label">TOTAL EMPLOYEES</div>
            <div class="stat-value">{total_employees}</div>
        </div>
        """, unsafe_allow_html=True)

    with col2:
        st.markdown(f"""
        <div class="stat-card">
            <div class="stat-label">TODAY'S RECORDS</div>
            <div class="stat-value">{total_today}</div>
        </div>
        """, unsafe_allow_html=True)

    with col3:
        st.markdown(f"""
        <div class="stat-card">
            <div class="stat-label">CHECKED IN</div>
            <div class="stat-value">{checked_in}</div>
        </div>
        """, unsafe_allow_html=True)

    with col4:
        st.markdown(f"""
        <div class="stat-card">
            <div class="stat-label">CHECKED OUT</div>
            <div class="stat-value">{checked_out}</div>
        </div>
        """, unsafe_allow_html=True)

    st.divider()

    st.subheader("Today's Attendance")

    records = get_attendance_records()

    today = date.today().strftime("%Y-%m-%d")

    today_records = [
        record for record in records
        if record[4] == today
    ]

    if today_records:

        dataframe = create_attendance_dataframe(
            today_records
        )

        st.dataframe(
            dataframe,
            width="stretch",
            hide_index=True
        )

    else:

        st.info("No attendance records available today.")


# --------------------------------------------------
# 8. EMPLOYEE DIRECTORY
# --------------------------------------------------

elif menu == "Employee Directory":

    st.header("Employee Directory")

    employees = get_all_employees()

    if employees:

        dataframe = pd.DataFrame(
            employees,
            columns=["Employee ID", "Employee Name"]
        )

        st.metric(
            "Registered Employees",
            len(employees)
        )

        st.dataframe(
            dataframe,
            width="stretch",
            hide_index=True
        )

    else:

        st.info("No employees registered yet.")


# --------------------------------------------------
# 9. EMPLOYEE REGISTRATION WITH CAMERA
# --------------------------------------------------

elif menu == "Register Employee":

    st.header("Register New Employee")

    employee_id = st.text_input("Employee ID")

    employee_name = st.text_input("Employee Name")

    # Capture a face using the camera or upload an image
    employee_image = employee_image_input("register")

    if st.button("Register Employee"):

        if employee_id and employee_name and employee_image:

            image_path = None

            try:

                image_path = save_temporary_image(
                    employee_image
                )

                result = register_employee(
                    employee_id.strip(),
                    employee_name.strip(),
                    image_path
                )

                st.success(result)

            except Exception as error:

                st.error(str(error))

            finally:

                if image_path and os.path.exists(image_path):
                    os.remove(image_path)

        else:

            st.warning("Please complete all fields and capture a face image.")


# --------------------------------------------------
# 10. EMPLOYEE CHECK-IN WITH CAMERA
# --------------------------------------------------

elif menu == "Employee Check-In":

    st.header("Employee Check-In")

    st.info("Capture your face or upload an employee image.")

    employee_image = employee_image_input("checkin")

    if st.button("Recognise and Check-In"):

        if employee_image:

            image_path = None

            try:

                image_path = save_temporary_image(
                    employee_image
                )

                result = employee_check_in(image_path)

                st.success(result)

            except Exception as error:

                st.error(str(error))

            finally:

                if image_path and os.path.exists(image_path):
                    os.remove(image_path)

        else:

            st.warning("Please capture or upload an employee image.")


# --------------------------------------------------
# 11. EMPLOYEE CHECK-OUT WITH CAMERA
# --------------------------------------------------

elif menu == "Employee Check-Out":

    st.header("Employee Check-Out")

    st.info("Capture your face or upload an employee image.")

    employee_image = employee_image_input("checkout")

    if st.button("Recognise and Check-Out"):

        if employee_image:

            image_path = None

            try:

                image_path = save_temporary_image(
                    employee_image
                )

                result = employee_check_out(image_path)

                st.success(result)

            except Exception as error:

                st.error(str(error))

            finally:

                if image_path and os.path.exists(image_path):
                    os.remove(image_path)

        else:

            st.warning("Please capture or upload an employee image.")


# --------------------------------------------------
# 12. ATTENDANCE RECORDS
# --------------------------------------------------

elif menu == "Attendance Records":

    st.header("Employee Attendance Records")

    records = get_attendance_records()

    if records:

        dataframe = create_attendance_dataframe(records)

        st.dataframe(
            dataframe,
            width="stretch",
            hide_index=True
        )

        csv_data = dataframe.to_csv(
            index=False
        ).encode("utf-8")

        st.download_button(
            label="Download Attendance CSV",
            data=csv_data,
            file_name="company_attendance.csv",
            mime="text/csv"
        )

    else:

        st.info("No attendance records available.")


# --------------------------------------------------
# 13. ATTENDANCE ANALYTICS
# --------------------------------------------------

elif menu == "Attendance Analytics":

    st.header("Attendance Analytics")

    records = get_attendance_records()

    if records:

        dataframe = create_attendance_dataframe(records)

        dataframe["Date"] = pd.to_datetime(
            dataframe["Date"]
        )

        st.subheader("Filter Attendance by Date")

        start_date, end_date = st.date_input(
            "Select Date Range",
            value=(
                dataframe["Date"].min().date(),
                dataframe["Date"].max().date()
            )
        )

        filtered_data = dataframe[
            (dataframe["Date"].dt.date >= start_date)
            &
            (dataframe["Date"].dt.date <= end_date)
        ]

        st.metric(
            "Filtered Attendance Records",
            len(filtered_data)
        )

        st.divider()

        st.subheader("Daily Attendance Overview")

        if not filtered_data.empty:

            daily_counts = (
                filtered_data.groupby("Date")
                .size()
                .reset_index(name="Employees")
            )

            daily_counts["Date"] = (
                daily_counts["Date"].dt.strftime("%Y-%m-%d")
            )

            daily_counts = daily_counts.set_index("Date")

            st.bar_chart(daily_counts)

        else:

            st.info("No records found for the selected dates.")

        st.divider()

        st.subheader("Employee Attendance History")

        employee_names = sorted(
            dataframe["Employee Name"].unique().tolist()
        )

        selected_employee = st.selectbox(
            "Select Employee",
            employee_names
        )

        employee_history = filtered_data[
            filtered_data["Employee Name"] == selected_employee
        ]

        st.dataframe(
            employee_history,
            width="stretch",
            hide_index=True
        )

        csv_data = filtered_data.to_csv(
            index=False
        ).encode("utf-8")

        st.download_button(
            label="Download Filtered Attendance Report",
            data=csv_data,
            file_name="filtered_attendance_report.csv",
            mime="text/csv"
        )

    else:

        st.info("Attendance data is not available yet.")
