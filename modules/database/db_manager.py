import sqlite3
from pathlib import Path


# Database location
BASE_DIR = Path(__file__).resolve().parent.parent
DB_PATH = BASE_DIR / "itsm.db"


def get_connection():
    connection = sqlite3.connect(DB_PATH)
    connection.row_factory = sqlite3.Row
    return connection


def initialize_database():

    connection = get_connection()

    connection.execute("""
        CREATE TABLE IF NOT EXISTS tickets (

            ticket_id INTEGER PRIMARY KEY AUTOINCREMENT,

            requester TEXT NOT NULL,
            title TEXT NOT NULL,
            description TEXT NOT NULL,

            category TEXT,
            priority TEXT DEFAULT 'Medium',
            assigned_team TEXT,

            status TEXT DEFAULT 'Open',

            created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
            updated_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,

            resolution TEXT,

            sla_deadline TIMESTAMP,
            resolved_at TIMESTAMP
        )
    """)

    # Add missing columns to existing databases
    existing_columns = [
        row["name"]
        for row in connection.execute(
            "PRAGMA table_info(tickets)"
        ).fetchall()
    ]

    new_columns = {
        "sla_deadline": "TIMESTAMP",
        "resolved_at": "TIMESTAMP"
    }

    for column, data_type in new_columns.items():

        if column not in existing_columns:

            connection.execute(
                f"ALTER TABLE tickets ADD COLUMN {column} {data_type}"
            )

    connection.commit()
    connection.close()
