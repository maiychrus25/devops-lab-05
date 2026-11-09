from contextlib import redirect_stdout
import io
import unittest

import main
from student import Student


class AddStudentTests(unittest.TestCase):
    def test_adds_new_student_without_losing_existing_records(self):
        original = Student("SV001", "Alice Nguyen", 20, "K20")
        students = [original]
        with redirect_stdout(io.StringIO()):
            result = main.add_student(students, "SV002", "Bob Tran", 21, "K21")
        self.assertIs(result, students)
        self.assertIs(students[0], original)
        self.assertEqual(students[1].to_dict(), {"student_id": "SV002", "name": "Bob Tran", "age": 21, "grade": "K21"})
        self.assertEqual(len(students), 2)

    def test_duplicate_id_keeps_original_record_and_list(self):
        original = Student("SV001", "Alice Nguyen", 20, "K20")
        students = [original]
        with redirect_stdout(io.StringIO()):
            result = main.add_student(students, "SV001", "Replacement", 99, "Other")
        self.assertIs(result, students)
        self.assertEqual(len(students), 1)
        self.assertIs(students[0], original)
        self.assertEqual(original.name, "Alice Nguyen")

    def test_adds_to_empty_list(self):
        students = []
        with redirect_stdout(io.StringIO()):
            result = main.add_student(students, "SV001", "Alice Nguyen", 20, "K20")
        self.assertIs(result, students)
        self.assertEqual([student.student_id for student in result], ["SV001"])


if __name__ == "__main__":
    unittest.main()
