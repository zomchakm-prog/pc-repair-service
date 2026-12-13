import sqlite3
from pathlib import Path
from contextlib import contextmanager

DATABASE_PATH = Path(__file__).resolve().parent.parent / "repair_service.db"


@contextmanager
def get_connection():
    connection = sqlite3.connect(DATABASE_PATH)
    connection.row_factory = sqlite3.Row
    connection.execute("PRAGMA foreign_keys = ON")

    try:
        yield connection
        connection.commit()
    except Exception:
        connection.rollback()
        raise
    finally:
        connection.close()


def initialize_database():
    with get_connection() as connection:
        connection.executescript("""
            CREATE TABLE IF NOT EXISTS customers (
                id INTEGER PRIMARY KEY,
                name TEXT NOT NULL
            );

            CREATE TABLE IF NOT EXISTS computers (
                id INTEGER PRIMARY KEY,
                manufacturer TEXT NOT NULL,
                model TEXT NOT NULL,
                serial_number TEXT NOT NULL UNIQUE
            );

            CREATE TABLE IF NOT EXISTS repair_requests (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                customer_id INTEGER NOT NULL,
                computer_id INTEGER NOT NULL,
                technician_id INTEGER,
                description TEXT NOT NULL CHECK (length(trim(description)) > 0),
                created_at TEXT NOT NULL DEFAULT CURRENT_TIMESTAMP,
                status TEXT NOT NULL DEFAULT 'Created'
                    CHECK (status IN (
                        'Created',
                        'Accepted',
                        'InProgress',
                        'Completed',
                        'Cancelled'
                    )),
                FOREIGN KEY (customer_id) REFERENCES customers(id),
                FOREIGN KEY (computer_id) REFERENCES computers(id)
            );

            INSERT OR IGNORE INTO customers (id, name)
            VALUES (1, 'Тестовий клієнт');

            INSERT OR IGNORE INTO computers (id, manufacturer, model, serial_number)
            VALUES (1, 'Lenovo', 'ThinkPad', 'TEST-001');
        """)