import unittest

from services import calculate_grade


class TestCalculateGrade(unittest.TestCase):
    def test_normal_values(self):
        self.assertEqual(calculate_grade(95), "A")
        self.assertEqual(calculate_grade(85), "B")
        self.assertEqual(calculate_grade(75), "C")
        self.assertEqual(calculate_grade(65), "D")
        self.assertEqual(calculate_grade(30), "F")

    def test_boundary_values(self):
        self.assertEqual(calculate_grade(100), "A")
        self.assertEqual(calculate_grade(90), "A")
        self.assertEqual(calculate_grade(89), "B")
        self.assertEqual(calculate_grade(80), "B")
        self.assertEqual(calculate_grade(79), "C")
        self.assertEqual(calculate_grade(70), "C")
        self.assertEqual(calculate_grade(69), "D")
        self.assertEqual(calculate_grade(60), "D")
        self.assertEqual(calculate_grade(59), "F")
        self.assertEqual(calculate_grade(0), "F")

    def test_invalid_values(self):
        for bad in (-1, 101, "abc", None):
            with self.assertRaises(ValueError):
                calculate_grade(bad)


if __name__ == "__main__":
    unittest.main()
