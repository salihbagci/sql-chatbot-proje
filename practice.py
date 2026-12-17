"""Read-only query practice against a disposable in-memory SQLite database."""
import sqlite3
from collections import Counter

SCHEMA = """
CREATE TABLE employees (id INTEGER PRIMARY KEY, name TEXT, department TEXT, salary INTEGER);
INSERT INTO employees VALUES (1,'Ada','AI',60000),(2,'Deniz','AI',50000),
(3,'Ece','Sales',40000),(4,'Can','Sales',45000),(5,'Mert','IT',55000);
"""
EXERCISES = {
    "AI departmanındaki çalışanların adları": "SELECT name FROM employees WHERE department='AI'",
    "Departman başına çalışan sayısı": "SELECT department, COUNT(*) FROM employees GROUP BY department",
    "55000 ve üzeri maaş alanların adları ve maaşları": "SELECT name, salary FROM employees WHERE salary >= 55000",
}
def execute(query):
    if len(query) > 4000:
        raise ValueError("Query too long.")
    with sqlite3.connect(":memory:") as db:
        db.executescript(SCHEMA)
        db.execute("PRAGMA query_only=ON")
        allowed = {sqlite3.SQLITE_SELECT, sqlite3.SQLITE_READ, sqlite3.SQLITE_FUNCTION}
        safe_functions = {"count","sum","avg","min","max","lower","upper","length","round","abs","coalesce","like","glob","substr","trim","distinct","total"}
        def authorize(action, arg1, arg2, dbname, source):
            if action not in allowed:
                return sqlite3.SQLITE_DENY
            if action == sqlite3.SQLITE_READ and (arg1 != "employees" or dbname not in ("main", None)):
                return sqlite3.SQLITE_DENY
            if action == sqlite3.SQLITE_FUNCTION and (arg2 or "").lower() not in safe_functions:
                return sqlite3.SQLITE_DENY
            return sqlite3.SQLITE_OK
        db.set_authorizer(authorize)
        budget = 100
        def progress():
            nonlocal budget
            budget -= 1
            return int(budget <= 0)
        db.set_progress_handler(progress, 1000)
        cursor = db.execute(query)
        if cursor.description is None:
            raise ValueError("SELECT query required.")
        rows = cursor.fetchmany(101)
        if len(rows) > 100:
            raise ValueError("Result exceeds 100 rows.")
        return [column[0] for column in cursor.description], rows

def grade(query, exercise):
    _, actual = execute(query)
    _, expected = execute(EXERCISES[exercise])
    return Counter(actual) == Counter(expected)
