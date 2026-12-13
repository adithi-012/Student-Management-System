
import json
from abc import ABC, abstractmethod
from pathlib import Path

FILE = Path(__file__).with_name("students.json")


# Abstraction
class Person(ABC):
    def __init__(self, name):
        self.name = name

    @abstractmethod
    def display(self):
        pass


# Inheritance
class Student(Person):
    def __init__(self, roll_no, name, marks):
        super().__init__(name)
        self.roll_no = roll_no
        self.__marks = marks

    # Encapsulation
    def get_marks(self):
        return self.__marks

    def calculate_grade(self):
        if self.__marks >= 90:
            return "A+"
        elif self.__marks >= 80:
            return "A"
        elif self.__marks >= 70:
            return "B"
        elif self.__marks >= 60:
            return "C"
        elif self.__marks >= 40:
            return "D"
        else:
            return "Fail"

    # Polymorphism
    def display(self):
        print(f"{self.roll_no:<12}{self.name:<20}"
              f"{self.__marks:<10}{self.calculate_grade()}")

    def to_dict(self):
        return {
            "roll_no": self.roll_no,
            "name": self.name,
            "marks": self.__marks
        }


class StudentManagementSystem:
    def __init__(self):
        self.students = []
        self.load_data()

    # File handling
    def load_data(self):
        try:
            with open(FILE, "r") as file:
                data = json.load(file)
                self.students = [
                    Student(**record) for record in data
                ]
        except FileNotFoundError:
            self.students = []
        except (json.JSONDecodeError, TypeError, KeyError):
            raise ValueError("Invalid student data file.")

    def save_data(self):
        with open(FILE, "w") as file:
            json.dump(
                [s.to_dict() for s in self.students],
                file, indent=4
            )

    def find_student(self, roll_no):
        for student in self.students:
            if student.roll_no == roll_no:
                return student
        return None

    def get_details(self):
        name = input("Enter student name: ").strip()
        if not name:
            raise ValueError("Name cannot be empty.")

        marks = float(input("Enter marks (0-100): "))
        if not 0 <= marks <= 100:
            raise ValueError("Marks must be between 0 and 100.")

        return name, marks

    def add_student(self):
        roll_no = input("Enter roll number: ").strip().upper()

        if not roll_no:
            print("Roll number cannot be empty.")
            return

        if self.find_student(roll_no):
            print("Roll number already exists.")
            return

        name, marks = self.get_details()
        self.students.append(Student(roll_no, name, marks))
        self.save_data()
        print("Student added successfully!")

    def display_students(self):
        if not self.students:
            print("No student records found.")
            return

        print("\nRoll No     Name                Marks     Grade")
        print("-" * 50)

        for student in self.students:
            student.display()

    def search_student(self):
        roll_no = input("Enter roll number: ").strip().upper()
        student = self.find_student(roll_no)

        if student:
            print("\nStudent found:")
            print("Name:", student.name)
            print("Roll Number:", student.roll_no)
            print("Marks:", student.get_marks())
            print("Grade:", student.calculate_grade())
        else:
            print("Student not found.")

    def update_student(self):
        roll_no = input("Enter roll number: ").strip().upper()
        student = self.find_student(roll_no)

        if student:
            name, marks = self.get_details()
            index = self.students.index(student)
            self.students[index] = Student(roll_no, name, marks)
            self.save_data()
            print("Student updated successfully!")
        else:
            print("Student not found.")

    def delete_student(self):
        roll_no = input("Enter roll number: ").strip().upper()
        student = self.find_student(roll_no)

        if student:
            self.students.remove(student)
            self.save_data()
            print("Student deleted successfully!")
        else:
            print("Student not found.")

    def run(self):
        while True:
            print("\n===== STUDENT MANAGEMENT SYSTEM =====")
            print("1. Add Student")
            print("2. Display All Students")
            print("3. Search Student")
            print("4. Update Student")
            print("5. Delete Student")
            print("6. Exit")

            try:
                choice = int(input("Enter your choice: "))

                if choice == 1:
                    self.add_student()
                elif choice == 2:
                    self.display_students()
                elif choice == 3:
                    self.search_student()
                elif choice == 4:
                    self.update_student()
                elif choice == 5:
                    self.delete_student()
                elif choice == 6:
                    print("Thank you! Exiting...")
                    break
                else:
                    print("Invalid choice.")

            except ValueError as error:
                print("Invalid input:", error)
            except OSError as error:
                print("File error:", error)


if __name__ == "__main__":
    try:
        system = StudentManagementSystem()
        system.run()
    except (ValueError, OSError) as error:
        print("Unable to start application:", error)
