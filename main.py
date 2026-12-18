import json
import datetime
import students as s
import labs as l

def main_menu():
    currentDay = datetime.date.today()
    print(f"Today is {currentDay}")
    students_list = s.read_students()
    labs_list = l.read_labs()

    while True:
        try:
            print("===== AWS CLOUDLAB CLI =====")
            print("1. Register Students")
            print("2. Register Labs")
            print("3. View Students")
            print("4. View Labs")
            print("5. Assign Students to a Lab")
            print("6. Exit")
            choice = int(input("Please enter your choice: "))
            if choice == 1:
                num_of_stu = s.get_stu_count()
                students_list = s.register_students(num_of_stu, s.read_students())
                s.save_students(students_list)
            elif choice == 2:
                num_of_labs = l.get_lab_count()
                labs_list = l.register_labs(num_of_labs, datetime.date.today(), l.read_labs())
                l.save_labs(labs_list)
            elif choice == 3:
                s.print_students()
            elif choice == 4:
                labs_list = l.read_labs()
                l.print_labs(datetime.date.today(), labs_list)
            elif choice == 5:
                labs_list = l.assign_students_to_lab(l.read_labs(), s.read_students())
                l.save_labs(labs_list)
            elif choice == 6:
                break
            else:
                print("Please enter one of the available numbers in the menu")
        except ValueError:
            print("Please enter one of the available numbers in the menu")

if __name__ == "__main__":
    main_menu()
