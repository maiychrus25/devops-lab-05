from contextlib import redirect_stdout
import io
import unittest

import main
from student import Student


class SearchStudentTests(unittest.TestCase):
    def setUp(self):
        self.students = [
            Student("SV001", "Alice Nguyen", 20, "K20"),
            Student("SV002", "Bob Tran", 21, "K20"),
            Student("SV003", "Charlie Le", 19, "K21"),
        ]

    def test_name_search_is_case_insensitive(self):
        with redirect_stdout(io.StringIO()):
            result = main.search_student(self.students, "nGuYeN")
        self.assertEqual(result, [self.students[0]])

    def test_partial_id_search_is_case_insensitive(self):
        with redirect_stdout(io.StringIO()):
            result = main.search_student(self.students, "v002")
        self.assertEqual(result, [self.students[1]])

    def test_preserves_source_records_and_matching_order(self):
        before = [student.to_dict() for student in self.students]
        with redirect_stdout(io.StringIO()):
            result = main.search_student(self.students, "li")
        self.assertEqual(result, [self.students[0], self.students[2]])
        self.assertEqual([student.to_dict() for student in self.students], before)

    def test_empty_keyword_matches_all_records(self):
        with redirect_stdout(io.StringIO()):
            result = main.search_student(self.students, "")
        self.assertEqual(result, self.students)

    def test_missing_keyword_returns_empty_list(self):
        with redirect_stdout(io.StringIO()):
            result = main.search_student(self.students, "not-found")
        self.assertEqual(result, [])

    def test_searches_empty_list(self):
        with redirect_stdout(io.StringIO()):
            result = main.search_student([], "Alice")
        self.assertEqual(result, [])


if __name__ == "__main__":
    unittest.main()
