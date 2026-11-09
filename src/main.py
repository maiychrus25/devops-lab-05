"""Console entry point for Student Manager."""
from student import Student


def add_student(students: list, student_id: str, name: str, age: int, grade: str) -> list:
    for student in students:
        if student.student_id == student_id:
            print(f"Mã sinh viên {student_id} đã tồn tại!")
            return students

    student = Student(student_id, name, age, grade)
    students.append(student)
    print(f"Đã thêm sinh viên: {student}")
    return students


def main():
    print("=" * 50)
    print("STUDENT MANAGER — DevOps Lab 5")
    print("=" * 50)

    students = [
        Student("SV001", "Nguyen Van A", 20, "K20"),
        Student("SV002", "Tran Thi B", 21, "K20"),
        Student("SV003", "Le Van C", 19, "K21"),
    ]

    students = add_student(students, "SV004", "Pham Thi D", 22, "K19")

    for student in students:
        print(f"  {student}")
    print(f"\nTotal: {len(students)} students")


if __name__ == "__main__":
    main()
