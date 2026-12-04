"""
Student Marks Report
Difficulty: Easy–Intermediate

Store student names and marks in a dictionary, then use functions
to display each student's average and grade.

Example:
Input:
How many students? 2
Student name: Asha
Marks (separated by spaces): 80 90 70
Student name: Ravi
Marks (separated by spaces): 60 65 55
"""

def calculate_average(marks):
    """Return the average of a list of marks."""
    return sum(marks) / len(marks)


def find_grade(average):
    """Convert an average mark into a simple letter grade."""
    if average >= 90:
        return "A"
    elif average >= 75:
        return "B"
    elif average >= 60:
        return "C"
    elif average >= 40:
        return "D"
    else:
        return "F"


# A dictionary stores each student's name as a key and marks as a value.
students = {}

student_count = int(input("How many students? "))

for _ in range(student_count):
    name = input("Student name: ").strip()

    # Convert the space-separated marks into a list of numbers.
    marks = [float(mark) for mark in input(
        "Marks (separated by spaces): "
    ).split()]

    # Store only students who have at least one mark.
    if marks:
        students[name] = marks
    else:
        print("No marks entered. Student was skipped.")

print("\nStudent Report")
print("--------------------")

# Visit each student and use the functions to calculate the result.
for name, marks in students.items():
    average = calculate_average(marks)
    grade = find_grade(average)

    print(f"Name: {name}")
    print(f"Average: {average:.2f}")
    print(f"Grade: {grade}")
    print("--------------------")
