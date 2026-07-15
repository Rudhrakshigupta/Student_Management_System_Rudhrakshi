from student import Student


class StudentManagement:
    def __init__(self):
        self.students = []

    def find_student(self, roll_no):
        for student in self.students:
            if student.roll_no == roll_no:
                return student
        return None

    def add_student(self):
        roll = int(input("Enter Roll Number: "))

        if self.find_student(roll):
            print("Roll Number already exists!")
            return

        name = input("Enter Name: ")
        marks = float(input("Enter Marks: "))

        if marks < 0 or marks > 100:
            print("Marks should be between 0 and 100.")
            return

        self.students.append(Student(roll, name, marks))
        print("Student Added Successfully!")

    def view_students(self):
        if not self.students:
            print("No Student Records Found.")
            return

        for student in self.students:
            print("-" * 35)
            print(f"Roll No : {student.roll_no}")
            print(f"Name    : {student.name}")
            print(f"Marks   : {student.marks}")
            print(f"Grade   : {student.get_grade()}")
        print("-" * 35)

    def search_student(self):
        roll = int(input("Enter Roll Number: "))
        student = self.find_student(roll)

        if student:
            print("-" * 35)
            print(f"Roll No : {student.roll_no}")
            print(f"Name    : {student.name}")
            print(f"Marks   : {student.marks}")
            print(f"Grade   : {student.get_grade()}")
            print("-" * 35)
        else:
            print("Student Not Found")

    def update_marks(self):
        roll = int(input("Enter Roll Number: "))
        student = self.find_student(roll)

        if student:
            marks = float(input("Enter New Marks: "))

            if 0 <= marks <= 100:
                student.marks = marks
                print("Marks Updated Successfully")
            else:
                print("Invalid Marks")
        else:
            print("Student Not Found")

    def delete_student(self):
        roll = int(input("Enter Roll Number: "))
        student = self.find_student(roll)

        if student:
            self.students.remove(student)
            print("Student Deleted Successfully")
        else:
            print("Student Not Found")

    def show_topper(self):
        if not self.students:
            print("No Student Records Found.")
            return

        topper = self.students[0]

        for student in self.students:
            if student.marks > topper.marks:
                topper = student

        print("\nTopper Details")
        print("-" * 35)
        print(f"Roll No : {topper.roll_no}")
        print(f"Name    : {topper.name}")
        print(f"Marks   : {topper.marks}")
        print(f"Grade   : {topper.get_grade()}")
        print("-" * 35)


def menu():
    sms = StudentManagement()

    while True:
        print("\n==============================")
        print(" Student Management System")
        print("==============================")
        print("1. Add Student")
        print("2. View Students")
        print("3. Search Student")
        print("4. Update Marks")
        print("5. Delete Student")
        print("6. Show Topper")
        print("7. Exit")

        choice = input("Enter your choice: ")

        if choice == "1":
            sms.add_student()

        elif choice == "2":
            sms.view_students()

        elif choice == "3":
            sms.search_student()

        elif choice == "4":
            sms.update_marks()

        elif choice == "5":
            sms.delete_student()

        elif choice == "6":
            sms.show_topper()

        elif choice == "7":
            print("Thank You!")
            break

        else:
            print("Invalid Choice")


if __name__ == "__main__":
    menu()