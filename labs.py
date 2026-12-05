import json
import datetime

def register_labs(currentDay):
    labs = []
    for i in range(3):
        labName = input("Please enter the lab name: ")
        while True:
            try:
                labDays = int(input("Please enter lab end date (in days): "))
                break
            except ValueError:
                print("Please enter an integer: ")
        labDeadline = currentDay + datetime.timedelta(days=labDays)
        labDeadline_str = labDeadline.isoformat()
        labDic = {
            "labName": labName,
            "labDeadline_str": labDeadline_str
        }
        labs.append(labDic)
    return labs

def print_labs(currentDay, labsList):
    for i in labsList:
        remaining_days = (i["labDeadline_str"] - currentDay).days
        if remaining_days >= 1:
            print(f"{i["labName"]}: Active ({remaining_days} remaining)")
        elif remaining_days == 0:
            print(f"{i["labName"]}: Due today")
        else:
            print(f"{i["labName"]}: Expired")

def read_labs():
    try:
    # Read the saved student data
        with open("labs.json", "r") as file:
            labs = json.load(file)
            # Convert deadline strings back into date objects
            for i in labs:
                i["labDeadline_str"] = datetime.date.fromisoformat(i["labDeadline_str"])
            
    except (FileNotFoundError, json.JSONDecodeError):
        labs = []
    return labs

def save_labs(labs):
    with open("labs.json", "w") as file:
        json.dump(labs, file, indent=4)