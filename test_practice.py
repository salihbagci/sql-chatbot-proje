import sqlite3
import unittest
from practice import execute, grade, EXERCISES

class PracticeTests(unittest.TestCase):
    def test_count(self):
        self.assertEqual(execute("SELECT COUNT(*) FROM employees")[1], [(5,)])
    def test_grade(self):
        for name, query in EXERCISES.items():
            self.assertTrue(grade(query, name))
    def test_wrong(self):
        self.assertFalse(grade("SELECT name FROM employees", next(iter(EXERCISES))))
    def test_write_denied(self):
        with self.assertRaises(sqlite3.Error):
            execute("DELETE FROM employees")
    def test_attach_denied(self):
        with self.assertRaises(sqlite3.Error):
            execute("ATTACH DATABASE ':memory:' AS other")
    def test_multiple_statements(self):
        with self.assertRaises(sqlite3.Error):
            execute("SELECT * FROM employees; SELECT 1")
    def test_function_denied(self):
        with self.assertRaises(sqlite3.Error):
            execute("SELECT randomblob(1000000000)")

if __name__ == "__main__":
    unittest.main()
