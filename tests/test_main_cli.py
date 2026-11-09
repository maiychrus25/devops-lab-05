from pathlib import Path
import subprocess
import sys
import unittest


class ConsoleTests(unittest.TestCase):
    def test_lists_the_original_students(self):
        root = Path(__file__).resolve().parents[1]
        result = subprocess.run([sys.executable, "src/main.py"], cwd=root, capture_output=True, text=True)
        self.assertEqual(result.returncode, 0, result.stderr)
        self.assertIn("STUDENT MANAGER", result.stdout)
        for student_id in ["SV001", "SV002", "SV003"]:
            self.assertIn(student_id, result.stdout)


if __name__ == "__main__":
    unittest.main()
