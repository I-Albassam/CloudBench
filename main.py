import json
import datetime
# help(datetime.date)
import students as s 
import labs as l

currentDay = datetime.date.today()
print(f"Today is {currentDay}")
students_list = s.read_students()
labs_list = l.read_labs()
def main_menu():
    while True:
        try:
            print("===== AWS CLOUDLAB CLI =====")
            print("1. Register Students")
            print("2. Register Labs")
            print("3. View Students")
            print("4. View Labs")
            print("5. Exit")
            choice = int(input("Please enter your choice: "))      
            if choice == 1:
                num_of_stu = s.get_stu_count()
                students = s.register_students(num_of_stu, students_list)
                s.save_students(students)
            elif choice == 2:
                labs = l.register_labs(currentDay)
                l.save_labs(labs)
            elif choice == 3:
                s.print_students()
            elif choice == 4:
                l.print_labs(currentDay, labs_list)
            elif choice == 5:
                break
            else:
                print("Please enter one of the available numbers in the menu")
        except ValueError:
            print("Please enter one of the available numbers in the menu")

main_menu()



























# students = s.read_students()
# num_of_stu = s.get_stu_count()
# students = s.register_students(num_of_stu, students)
# labs = l.register_labs(currentDay)
# l.print_labs(currentDay, labs)

# s.save_students(students)
# s.print_students(students)


# def printing(list):
#     for i in list:
#         print(f"{i["name"]} | Labs: {i["labs"]} | Status: {i["status"]}")

# num_of_stu = int(input("please enter number of students: "))

# list = []
# status = ""
# for i in range(num_of_stu):
#     name = input("Please enter student name: ")

#     while True:
#         try:
#             labs = int(get_lab_count())
#             break
#         except ValueError:
#             print("Please enter an integer.")
    
#     if labs <= 0:
#         status = "Rejected"
#     else:
#         status = "Accepted"
#     diction = {
#         "name": name,
#         "labs": labs,
#         "status": status
#     }
#     list.append(diction)
# #p = printing(list)

# # Open a file and save the student data
# with open("students.json", "w") as file:
#     json.dump(list, file, indent=4)

# # Read the saved student data
# with open("students.json", "r") as file:
#     students = json.load(file)

# #print(students)

# p = printing(students)





# name = input("Please enter your name: ")
# nickname = input("nickname: ")
# age = input("Your age: ")
# uni = input("Your University name: ")

# print(f"My name is {name}, but people call me \"{nickname}\", I'm {age} years old, I study in {uni}")


# if name == "ib":
#     print("dyshjgfiauysgiyriyagtuiygaiughwIUGWIUGH")

# #exponent 3 x 10^8
# print(3e8)

# print("\"I'm\" \"\"learning\"\" \"\"python\"\"", sep="\n")
# #or
# print( '"Im"', '""learning""', '"""python"""' , sep="\n")

# container = boto3.client


# arr = []

# for i in range(3):
#     arr.append(input("please enter letter: "))
# print(arr)

# for i in arr:
#     if i == "b":
#         print("letter found")

# for i in range(len(list)):
#         if list[i] == "Rejected" or list[i] == "Accepted":
#             print(list[i])
#         else:
#             print(list[i], " | ", end = "")




