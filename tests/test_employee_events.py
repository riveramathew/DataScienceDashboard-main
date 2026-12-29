import sqlite3
from pathlib import Path
import pytest

# Path to the SQLite database file
@pytest.fixture
def db_path():
    project_root = Path(__file__).resolve().parents[2]  # Go up 2 levels from tests/
    return project_root / "python-package" / "employee_events" / "employee_events.db"


# Test if the database file exists
def test_db_exists(db_path):
    assert db_path.exists(), f"Database not found at {db_path}"


# Helper function to check table existence
def table_exists(db_path, table_name):
    with sqlite3.connect(db_path) as conn:
        cursor = conn.cursor()
        cursor.execute("""
            SELECT name FROM sqlite_master
            WHERE type='table' AND name=?
        """, (table_name,))
        return cursor.fetchone() is not None


# Test if 'employee' table exists
def test_employee_events_table_exists(db_path):
    assert table_exists(db_path, "employee_events"), "Missing table: employee_events"


# Test if 'team' table exists
def test_team_table_exists(db_path):
    assert table_exists(db_path, "team"), "Missing table: team"


# Test if 'employee_event' table exists
def test_employee_events_table_exists(db_path):
    assert table_exists(db_path, "employee_events"), "Missing table: employee_events"