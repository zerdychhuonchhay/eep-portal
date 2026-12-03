import os
import sqlite3


def upgrade_subjects_table():
    """Adds the optional khmer_name column to the subjects table if missing."""
    db_path = "eep.db"

    if not os.path.exists(db_path):
        print(f"Error: Could not find '{db_path}'.")
        return

    print(f"Connecting to {db_path}...")
    conn = sqlite3.connect(db_path)
    cursor = conn.cursor()

    try:
        cursor.execute("PRAGMA table_info(subjects)")
        existing_columns = [row[1] for row in cursor.fetchall()]

        if "khmer_name" in existing_columns:
            print("Column 'khmer_name' already exists on 'subjects'.")
        else:
            cursor.execute("ALTER TABLE subjects ADD COLUMN khmer_name TEXT;")
            conn.commit()
            print("Successfully added column 'khmer_name' to 'subjects'.")
    except sqlite3.Error as e:
        print(f"Database error: {e}")
    finally:
        conn.close()


if __name__ == "__main__":
    upgrade_subjects_table()