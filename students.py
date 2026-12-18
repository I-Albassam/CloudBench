import json
import uuid

def get_stu_count():
    while True:
        try:
            value = int(input("please enter number of students: "))
            if value <= 0:
                print("Please enter a number greater than zero.")
                continue
            return value
        except ValueError:
            print("Please enter an integer.")

def get_lab_count(name):
    while True:
        try:
            value = int(input(f"please enter number of labs for {name}: "))
            if value < 0:
                print("Please enter zero or a positive number.")
                continue
            return value
        except ValueError:
            print("Please enter an integer.")

def get_lab_duration(name):
    while True:
        try:
            value = int(input(f"please enter the duration for {name} in days: "))
            if value < 0:
                print("Please enter zero or a positive number.")
                continue
            return value
        except ValueError:
            print("Please enter an integer.")

def print_students():
    sList = read_students()
    for i in sList:
        print(f"{i['id']} | {i['name']} | Labs: {i['labs']} | Duration: {i['duration']} | Status: {i['status']}")

def read_students():
    try:
        # Read the saved student data
        with open("students.json", "r") as file:
            students = json.load(file)
    except (FileNotFoundError, json.JSONDecodeError):
        students = []

    # Add IDs to records saved before IDs were introduced.
    used_ids = []
    changed = False
    for i in students:
        if not i.get("id") or i["id"] in used_ids:
            i["id"] = uuid.uuid4().hex[:8]
            while i["id"] in used_ids:
                i["id"] = uuid.uuid4().hex[:8]
            changed = True
        used_ids.append(i["id"])
    if changed:
        save_students(students)
    return students

def register_students(num_of_stu, students):
    for i in range(num_of_stu):
        name = input("Please enter student name: ")
        labs = get_lab_count(name)
        duration = get_lab_duration(name)

        if labs <= 0:
            status = "Rejected"
        else:
            status = "Accepted"

        student_id = uuid.uuid4().hex[:8]
        while any(student.get("id") == student_id for student in students):
            student_id = uuid.uuid4().hex[:8]

        diction = {
            "id": student_id,
            "name": name,
            "labs": labs,
            "duration": duration,
            "status": status
        }
        students.append(diction)
    return students

def save_students(students):
    with open("students.json", "w") as file:
        json.dump(students, file, indent=4)
