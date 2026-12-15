

from student import Student, StudentManager, get_valid_marks, get_valid_name

manager = StudentManager()
manager.load_students()


def main():
    while True:
        print("\n===== STUDENT MANAGEMENT SYSTEM =====")
        print("1. Add Student")
        print("2. Display All Students")
        print("3. Search Student")
        print("4. Update Student")
        print("5. Delete Student")
        print("6. Exit")

        choice = input("Enter Your Choice: ").strip()

        if choice == "1":
            roll_no = input("Enter Roll Number: ").strip()

            if not roll_no:
                print("Roll Number cannot be empty!")
                continue

            if manager.check_roll_no(roll_no):
                print("Roll Number Already Exists!")
                continue

            name = get_valid_name()
            python = get_valid_marks("Python Marks: ")
            math = get_valid_marks("Math Marks: ")
            english = get_valid_marks("English Marks: ")

            student = Student(roll_no, name, python, math, english)
            manager.add_student(student)

        elif choice == "2":
            manager.display_all_students()

        elif choice == "3":
            roll_no = input("Enter Roll Number: ").strip()
            manager.search_student(roll_no)

        elif choice == "4":
            roll_no = input("Enter Roll Number: ").strip()
            manager.update_student(roll_no)

        elif choice == "5":
            roll_no = input("Enter Roll Number: ").strip()
            manager.delete_student(roll_no)

        elif choice == "6":
            print("Thank You!")
            break

        else:
            print("Invalid Choice!")


if __name__ == "__main__":
    main()

