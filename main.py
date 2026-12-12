
from student import Student, StudentManager


manager = StudentManager()


def main():

    while True:

        print("\n===== STUDENT MANAGEMENT SYSTEM =====")
        print("1. Add Student")
        print("2. View All Students")
        print("3. Search Student")
        print("4. Update Student")
        print("5. Delete Student")
        print("6. Exit")

        choice = input("\nEnter your choice: ")

        if choice == "1":

            roll_no = input("Enter Roll Number: ")
            name = input("Enter Name: ")

            python = float(input("Enter Python Marks: "))
            math = float(input("Enter Math Marks: "))
            english = float(input("Enter English Marks: "))

            student = Student(roll_no, name, python, math, english)
            manager.add_student(student)

        elif choice == "2":

            manager.view_students()

        elif choice == "3":

            roll_no = input("Enter Roll Number: ")
            manager.search_student(roll_no)

        elif choice == "4":

            roll_no = input("Enter Roll Number: ")
            name = input("Enter New Name: ")

            python = float(input("Enter New Python Marks: "))
            math = float(input("Enter New Math Marks: "))
            english = float(input("Enter New English Marks: "))

            manager.update_student(
                roll_no, name, python, math, english
            )

        elif choice == "5":

            roll_no = input("Enter Roll Number: ")
            manager.delete_student(roll_no)

        elif choice == "6":

            print("Thank you for using Student Management System!")
            break

        else:

            print("Invalid choice! Please try again.")


if __name__ == "__main__":
    main()
