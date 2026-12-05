import json

def get_stu_count():
    while True:
        try:
            value = int(input(f"please enter number of students: "))
            return value
        except ValueError:
            print("Please enter an integer.")

def get_lab_count(name):
    value = input(f"please enter number of labs for {name}: ")
    return value

def get_lab_duration(name):
    while True:
        try:
            value = int(input(f"please enter the duration for {name} in days: "))
            return value
        except ValueError:
            print("Please enter an integer.")

def print_students():
    sList = read_students()
    for i in sList:
        print(f"{i["name"]} | Labs: {i["labs"]} | Duration: {i["duration"]} | Status: {i["status"]}")

def read_students():
    try:
    # Read the saved student data
        with open("students.json", "r") as file:
            students = json.load(file)
        return students
            
    except (FileNotFoundError, json.JSONDecodeError):
        students = []
    return students

def register_students(num_of_stu, students):
    status = ""
    for i in range(num_of_stu):
        name = input("Please enter student name: ")

        while True:
            try:
                labs = int(get_lab_count(name))
                duration = int((get_lab_duration(name)))
                break
            except ValueError:
                print("Please enter an integer.")
    
        if labs <= 0:
            status = "Rejected"
        else:
            status = "Accepted"

        diction = {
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