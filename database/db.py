import sqlite3
from pathlib import Path

# Path to the SQLite database file
BASE_DIR = Path(__file__).resolve().parent.parent
DB_PATH = BASE_DIR / "library.db"


def get_connection():
    """
    Creates and returns a SQLite database connection
    with foreign key support enabled.
    """
    conn = sqlite3.connect(DB_PATH)
    conn.row_factory = sqlite3.Row  # Access columns by name
    conn.execute("PRAGMA foreign_keys = ON")
    return conn

def get_tables():
    """
    Returns a list of user-defined table names in the database.
    """
    with get_connection() as conn:
        cursor = conn.execute("""
            SELECT name
            FROM sqlite_master
            WHERE type='table'
              AND name NOT LIKE 'sqlite_%'
            ORDER BY name
        """)
        return [row["name"] for row in cursor.fetchall()]

def table_exists(name):
    """
    Checks if a table exists
    """
    return name in get_tables()

def get_columns(table_name):
    """
    Returns a list of column names for a given table.
    """
    with get_connection() as conn:
        cursor = conn.execute(f"PRAGMA table_info({table_name})")
        return [row["name"] for row in cursor.fetchall()]

def column_exists(table_name, column_name):
    """
    Checks if a column exists
    """
    return column_name in get_columns(table_name)