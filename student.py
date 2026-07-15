class Student:
    def __init__(self, roll_no, name, marks):
        self.roll_no = roll_no
        self.name = name
        self.marks = marks

    
    def calculate_grade(marks):
        if 90 <= marks <= 100:
            return "A+"
        elif 80 <= marks <= 89:
            return "A"
        elif 70 <= marks <= 79:
            return "B"
        elif 60 <= marks <= 69:
            return "C"
        elif 40 <= marks <= 59:
            return "D"
        else:
            return "Fail"

    def get_grade(self):
        return Student.calculate_grade(self.marks)