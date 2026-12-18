import json
import datetime
import uuid

def get_lab_count():
    while True:
        try:
            value = int(input("please enter number of labs: "))
            if value <= 0:
                print("Please enter a number greater than zero.")
                continue
            return value
        except ValueError:
            print("Please enter an integer.")

def register_labs(num_of_labs, currentDay, labsList):
    for i in range(num_of_labs):
        labName = input("Please enter the lab name: ")
        while True:
            try:
                labDays = int(input("Please enter lab end date (in days): "))
                if labDays < 0:
                    print("Please enter zero or a positive number of days.")
                    continue
                break
            except ValueError:
                print("Please enter an integer: ")
        labDeadline = currentDay + datetime.timedelta(days=labDays)
        labDeadline_str = labDeadline.isoformat()
        lab_id = uuid.uuid4().hex[:8]
        while any(lab.get("id") == lab_id for lab in labsList):
            lab_id = uuid.uuid4().hex[:8]
        labDic = {
            "id": lab_id,
            "labName": labName,
            "labDeadline_str": labDeadline_str,
            "studentIds": []
        }
        labsList.append(labDic)
    return labsList

def assign_students_to_lab(labsList, studentsList):
    if not labsList or not studentsList:
        print("Register at least one student and one lab first.")
        return labsList

    for i in labsList:
        print(f"{i['id']} | {i['labName']}")
    lab_id = input("Please enter the lab ID: ").strip()
    lab = None
    for i in labsList:
        if i["id"] == lab_id:
            lab = i
            break
    if lab is None:
        print("Lab ID not found.")
        return labsList

    for i in studentsList:
        print(f"{i['id']} | {i['name']}")
    student_ids = input("Please enter student IDs separated by commas (blank removes all): ")
    student_ids = [i.strip() for i in student_ids.split(",") if i.strip()]
    available_ids = [i["id"] for i in studentsList]
    for i in student_ids:
        if i not in available_ids:
            print(f"Student ID {i} was not found. Assignments were not changed.")
            return labsList

    lab["studentIds"] = []
    for i in student_ids:
        if i not in lab["studentIds"]:
            lab["studentIds"].append(i)
    return labsList

def print_labs(currentDay, labsList):
    for i in labsList:
        labDeadline = datetime.date.fromisoformat(i["labDeadline_str"])
        remaining_days = (labDeadline - currentDay).days
        if remaining_days >= 1:
            print(f"{i['id']} | {i['labName']}: Active ({remaining_days} remaining) | Students: {', '.join(i['studentIds']) or 'None'}")
        elif remaining_days == 0:
            print(f"{i['id']} | {i['labName']}: Due today | Students: {', '.join(i['studentIds']) or 'None'}")
        else:
            print(f"{i['id']} | {i['labName']}: Expired | Students: {', '.join(i['studentIds']) or 'None'}")

def read_labs():
    try:
        # Read the saved lab data
        with open("labs.json", "r") as file:
            labs = json.load(file)
    except (FileNotFoundError, json.JSONDecodeError):
        labs = []

    # Add IDs and assignment lists to records saved before these fields existed.
    used_ids = []
    for i in labs:
        changed = False
        if not i.get("id") or i["id"] in used_ids:
            i["id"] = uuid.uuid4().hex[:8]
            while i["id"] in used_ids:
                i["id"] = uuid.uuid4().hex[:8]
            changed = True
        used_ids.append(i["id"])
        if "studentIds" not in i:
            i["studentIds"] = []
            changed = True
        if changed:
            save_labs(labs)
    return labs

def save_labs(labs):
    with open("labs.json", "w") as file:
        json.dump(labs, file, indent=4)
