# -------------------------------
# Student Class
# -------------------------------
class Student:
    # Common variable for all students
    school = "Bright Future Public School"

    # Constructor to initialize student details
    def __init__(self, name, age, score):
        self.name = name
        self.age = age
        self.score = score

    # Show basic information about student
    def display_info(self):
        print(f"{self.name} is {self.age} years old and scored {self.score} marks.")

    # Check if student has passed
    def has_passed(self):
        return self.score >= 50

    # String format for printing student object
    def __str__(self):
        return f"Student(Name: {self.name}, Age: {self.age}, Score: {self.score})"


# -------------------------------
# Teacher Class
# -------------------------------
class Teacher:
    # Constructor to set teacher information
    def __init__(self, name, subject):
        self.name = name
        self.subject = subject

    # Method to print teaching message
    def teach(self):
        print(f"{self.name} is teaching {self.subject}.")


# -------------------------------
# Course Class
# -------------------------------
class Course:
    # Constructor to set course title
    def __init__(self, title):
        self.title = title
        self.students = []

    # Add a new student to this course
    def add_student(self, student):
        self.students.append(student)

    # Find the average score of all students
    def average_score(self):
        if not self.students:
            return 0
        total = sum(student.score for student in self.students)
        return total / len(self.students)


# -------------------------------
# Testing Classes
# -------------------------------

# Creating student objects
student1 = Student("Hamza Tariq", 18, 90)
student2 = Student("Ali Raza", 19, 48)

# Using methods of Student class
student1.display_info()
print("Passed?", student1.has_passed())
print("School:", student1.school)

# Creating teacher object and calling method
teacher = Teacher("Sir Noman", "Computer Science")
teacher.teach()

# Creating course and adding students
course = Course("Python Programming")
course.add_student(student1)
course.add_student(student2)

# Printing average score
print("Average Score:", course.average_score())

# Using __str__ method to display student
print(student1)

# Using dir() to see attributes/methods of student1
print("\nDIR of student1:")
print(dir(student1))
