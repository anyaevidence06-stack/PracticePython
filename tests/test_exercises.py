"""Tests for the PracticePython exercises.

Each exercise is a script that reads from the keyboard and prints a result.
These tests run each script the same way a person would: they type an
input, then check what the script prints. The solution files are not
changed or imported.

Run from the repository root:
    python -m unittest discover -s tests -v
"""

import subprocess
import sys
import unittest
from datetime import date
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent


def run_exercise(folder, typed_input=""):
    """Run <folder>/main.py, type `typed_input`, and return what it prints."""
    result = subprocess.run(
        [sys.executable, str(ROOT / folder / "main.py")],
        input=typed_input,
        capture_output=True,
        text=True,
        timeout=10,
    )
    return result.stdout


class TestCharacterInput(unittest.TestCase):
    """Exercise 01: tell the user the year they turn 100."""

    def test_year_turning_100(self):
        output = run_exercise("01_Character_Input", "Ada\n30\n")
        expected_year = date.today().year + (100 - 30)
        # The script uses 2026 as the current year, so this test will start
        # failing in 2027. See "Known limitations" in the README.
        self.assertIn(f"Ada, you will turn 100 years old in {expected_year}", output)


class TestOddOrEven(unittest.TestCase):
    """Exercise 02: say whether a number is odd or even."""

    def test_even_number(self):
        self.assertIn("even number", run_exercise("02_Odd_Or_Even", "4\n"))

    def test_odd_number(self):
        self.assertIn("odd number", run_exercise("02_Odd_Or_Even", "7\n"))

    def test_zero_is_even(self):
        self.assertIn("even number", run_exercise("02_Odd_Or_Even", "0\n"))

    def test_multiple_of_four_extra(self):
        self.assertIn("16 is a multiple of 4", run_exercise("02_Odd_Or_Even", "4\n"))


class TestListLessThanTen(unittest.TestCase):
    """Exercise 03: keep only the numbers smaller than a limit."""

    def test_limit_of_five(self):
        self.assertIn("[1, 1, 2, 3]", run_exercise("03_List_Less_Than_Ten", "5\n"))

    def test_limit_below_every_number(self):
        self.assertIn("[]", run_exercise("03_List_Less_Than_Ten", "1\n"))

    def test_limit_above_every_number(self):
        output = run_exercise("03_List_Less_Than_Ten", "100\n")
        self.assertIn("[1, 1, 2, 3, 5, 8, 18, 21, 34, 55, 89]", output)


class TestDivisors(unittest.TestCase):
    """Exercise 04: list every divisor of a number."""

    def test_divisors_of_twelve(self):
        self.assertIn("[1, 2, 3, 4, 6, 12]", run_exercise("04_Divisors", "12\n"))

    def test_divisors_of_one(self):
        self.assertIn("[1]", run_exercise("04_Divisors", "1\n"))

    def test_divisors_of_a_prime(self):
        self.assertIn("[1, 13]", run_exercise("04_Divisors", "13\n"))


class TestListOverlap(unittest.TestCase):
    """Exercise 05: numbers in both lists, without duplicates."""

    def test_common_elements_without_duplicates(self):
        self.assertIn("[1, 2, 3, 5, 8, 13]", run_exercise("05_List_Overlap"))


class TestStringLists(unittest.TestCase):
    """Exercise 06: say whether a word is a palindrome."""

    def test_palindrome(self):
        output = run_exercise("06_String_Lists", "racecar\n")
        self.assertIn("is a palindrome", output)

    def test_capital_letters_are_ignored(self):
        output = run_exercise("06_String_Lists", "Level\n")
        self.assertIn("is a palindrome", output)

    def test_not_a_palindrome(self):
        output = run_exercise("06_String_Lists", "hello\n")
        self.assertIn("is not a palindrome", output)


class TestListComprehensions(unittest.TestCase):
    """Exercise 07: keep only the even numbers."""

    def test_even_numbers_only(self):
        self.assertIn("[4, 16, 36, 64, 100]", run_exercise("07_List_Comprehensions"))


if __name__ == "__main__":
    unittest.main()
