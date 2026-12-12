
import csv
import os


# =========================
# STUDENT CLASS
# =========================

class Student:
    def __init__(self, roll_no, name, python, math, english):
        self.roll_no = roll_no
        self.name = name
        self.python = python
        self.math = math
        self.english = english

    def calculate_total(self):
        return self.python + self.math + self.english

    def calculate_percentage(self):
        return (self.calculate_total() / 300) * 100

    def display_details(self):
        print("\nRoll No:", self.roll_no)
        print("Name:", self.name)
        print("Python:", self.python)
        print("Math:", self.math)
        print("English:", self.english)
        print("Total:", self.calculate_total())
        print("Percentage:", round(self.calculate_percentage(), 2))


# =========================
# STUDENT MANAGER CLASS
# =========================

class StudentManager:

    def __init__(self):
        self.students = []
        self.filename = "students.csv"

    def save_students(self):
        with open(self.filename, "w", newline="", encoding="utf-8") as file:
            writer = csv.writer(file)

            writer.writerow(["Roll No", "Name", "Python", "Math", "English"])

            for student in self.students:
                writer.writerow([
                    student.roll_no,
                    student.name,
                    student.python,
                    student.math,
                    student.english
                ])

    def load_students(self):
        if not os.path.exists(self.filename):
            return

        with open(self.filename, "r", newline="", encoding="utf-8") as file:
            reader = csv.reader(file)
            next(reader, None)

            for row in reader:
                if len(row) == 5:
                    student = Student(
                        row[0],
                        row[1],
                        float(row[2]),
                        float(row[3]),
                        float(row[4])
                    )
                    self.students.append(student)

    def check_roll_no(self, roll_no):
        for student in self.students:
            if student.roll_no == roll_no:
                return True
        return False

    def add_student(self, student):
        if self.check_roll_no(student.roll_no):
            print("Roll Number Already Exists!")
            return

        self.students.append(student)
        self.save_students()
        print("Student Added Successfully!")

    def display_all_students(self):
        if not self.students:
            print("No Students Found!")
            return

        for student in self.students:
            student.display_details()

    def search_student(self, roll_no):
        for student in self.students:
            if student.roll_no == roll_no:
                student.display_details()
                return

        print("Student Not Found!")

    def update_student(self, roll_no):
        for student in self.students:
            if student.roll_no == roll_no:
                print("Enter New Marks:")

                student.python = get_valid_marks("Python Marks: ")
                student.math = get_valid_marks("Math Marks: ")
                student.english = get_valid_marks("English Marks: ")

                self.save_students()
                print("Student Updated Successfully!")
                return

        print("Student Not Found!")

    def delete_student(self, roll_no):
        for student in self.students:
            if student.roll_no == roll_no:
                self.students.remove(student)
                self.save_students()
                print("Student Deleted Successfully!")
                return

        print("Student Not Found!")


# =========================
# INPUT VALIDATION FUNCTIONS
# =========================

def get_valid_marks(message):
    while True:
        try:
            marks = float(input(message))

            if 0 <= marks <= 100:
                return marks

            print("Marks must be between 0 and 100!")

        except ValueError:
            print("Please enter numbers only!")


def get_valid_name():
    while True:
        name = input("Enter Student Name: ").strip()

        if name:
            return name

        print("Name cannot be empty!")


# =========================
# MAIN PROGRAM
# =========================

manager = StudentManager()
manager.load_students()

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

        python = get_valid_marks("Enter Python Marks: ")
        math = get_valid_marks("Enter Math Marks: ")
        english = get_valid_marks("Enter English Marks: ")

        student = Student(roll_no, name, python, math, english)

        manager.add_student(student)

    elif choice == "2":
        manager.display_all_students()

    elif choice == "3":
        roll_no = input("Enter Roll Number to Search: ").strip()
        manager.search_student(roll_no)

    elif choice == "4":
        roll_no = input("Enter Roll Number to Update: ").strip()
        manager.update_student(roll_no)

    elif choice == "5":
        roll_no = input("Enter Roll Number to Delete: ").strip()
        manager.delete_student(roll_no)

    elif choice == "6":
        print("Thank You!")
        break

    else:
        print("Invalid Choice!")

