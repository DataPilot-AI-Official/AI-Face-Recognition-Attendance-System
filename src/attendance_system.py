
from src.employee_registry import recognize_employee
from src.attendance_manager import check_in, check_out


# Recognise an employee and record check-in
def employee_check_in(image_path):

    # Identify the employee using their face
    employee = recognize_employee(image_path)

    if employee is None:
        return "Employee not recognised."

    # Record employee attendance
    result = check_in(
        employee["employee_id"],
        employee["employee_name"]
    )

    return result


# Recognise an employee and record check-out
def employee_check_out(image_path):

    # Identify the employee using their face
    employee = recognize_employee(image_path)

    if employee is None:
        return "Employee not recognised."

    # Record employee check-out
    result = check_out(employee["employee_id"])

    return result
