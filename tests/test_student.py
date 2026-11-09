import unittest

from student import Student


class StudentTests(unittest.TestCase):
    def test_preserves_all_fields_in_dictionary(self):
        student = Student("SV001", "Alice Nguyen", 20, "K20")
        self.assertEqual(student.to_dict(), {"student_id": "SV001", "name": "Alice Nguyen", "age": 20, "grade": "K20"})

    def test_string_representation_contains_student_details(self):
        student = Student("SV002", "Bob Tran", 21, "K21")
        self.assertEqual(str(student), "Student(id=SV002, name='Bob Tran', age=21, grade='K21')")


if __name__ == "__main__":
    unittest.main()
