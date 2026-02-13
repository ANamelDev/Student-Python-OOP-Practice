import re  # Only used for the bonus email validation


class Student:
    """Represents a student with a name, email, and a list of grades."""

    def __init__(self, name: str, email: str, grades: list[int]):
        self.name = name
        self.email = email
        self.grades = grades  # store grades in a list so we can add/remove later

    def add_grade(self, grade: int) -> None:
        """Adds a grade (int) to the student's grade list."""
        self.grades.append(grade)

    def average_grade(self) -> float:
        """Returns the average of the student's grades."""
        # Avoid division by zero if the grades list is empty
        if len(self.grades) == 0:
            return 0.0
        return sum(self.grades) / len(self.grades)

    def display_info(self) -> None:
        """Prints the student's basic info."""
        print(f"Name: {self.name}")
        print(f"Email: {self.email}")
        print(f"Grades: {self.grades}")

    def grades_tuple(self) -> tuple:
        """Returns the student's grades as a tuple."""
        return tuple(self.grades)


# Part 2: Create 3 student objects
student1 = Student("Alex", "alex@example.com", [88, 92, 76])
student2 = Student("Bri", "bri@example.com", [95, 90, 85])
student3 = Student("Casey", "casey@example.com", [100, 89, 91])

students = [student1, student2, student3]

# Add 2 new grades to each student using add_grade
student1.add_grade(84)
student1.add_grade(93)

student2.add_grade(78)
student2.add_grade(99)

student3.add_grade(87)
student3.add_grade(94)

# Part 3: Dictionary mapping email -> Student object
student_dict = {
    student1.email: student1,
    student2.email: student2,
    student3.email: student3
}


def get_student_by_email(email: str):
    """Safely retrieve a student from the dictionary using .get()."""
    return student_dict.get(email)


# Create a set of all unique grades across all students
unique_grades = set()
for s in students:
    for g in s.grades:
        unique_grades.add(g)

print("\n--- Student Info + Averages ---")
for s in students:
    s.display_info()
    print(f"Average Grade: {s.average_grade():.2f}")
    print("-" * 30)

print("\n--- Lookup by Email ---")
lookup_email = "bri@example.com"
found_student = get_student_by_email(lookup_email)
if found_student:
    print(f"Found student for {lookup_email}: {found_student.name}")
else:
    print(f"No student found for {lookup_email}")

print("\n--- Unique Grades Set ---")
print(unique_grades)

# Part 4: Tuple practice + immutability demo
print("\n--- Tuple Immutability Demo ---")
for s in students:
    grades_as_tuple = s.grades_tuple()
    print(f"{s.name}'s grades tuple: {grades_as_tuple}")

    # Try to change a tuple value to prove it's immutable
    try:
        grades_as_tuple[0] = 999  # this will raise a TypeError
    except TypeError:
        print("Tuples are immutable: you cannot change a tuple item directly.")
    print("-" * 30)

# Part 5: List operations
print("\n--- List Operations ---")
for s in students:
    if len(s.grades) > 0:
        removed = s.grades.pop()  # remove last grade
        print(f"{s.name}: removed last grade {removed}")

    # Print first and last grade if grades still exist
    if len(s.grades) > 0:
        first_grade = s.grades[0]
        last_grade = s.grades[-1]
        print(f"{s.name}: first grade = {first_grade}, last grade = {last_grade}")
    else:
        print(f"{s.name}: no grades left to show first/last.")

    print(f"{s.name}: number of grades = {len(s.grades)}")
    print("-" * 30)

# Part 6 (Bonus): Email validation + count grades above 90
print("\n--- Bonus ---")
email_pattern = r"^[\w.-]+@[\w-]+\.[a-z]{2,3}$"

for s in students:
    if re.search(email_pattern, s.email):
        print(f"{s.email} is a valid email format")
    else:
        print(f"{s.email} is NOT a valid email format")

count_above_90 = 0
for s in students:
    for g in s.grades:
        if g > 90:
            count_above_90 += 1

print(f"Total grades above 90 across all students: {count_above_90}")
