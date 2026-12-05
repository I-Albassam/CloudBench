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