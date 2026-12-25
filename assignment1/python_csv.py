import argparse
import csv
import sqlite3
from pathlib import Path


BASE_DIR = Path(__file__).resolve().parent
DB_PATH = BASE_DIR / "users.db"


def import_users(csv_file):

    users = []

    # Read user details from CSV
    with csv_file.open("r", encoding="utf-8-sig", newline="") as file:
        reader = csv.DictReader(file)

        if not reader.fieldnames or not {"name", "email"}.issubset(reader.fieldnames):
            raise ValueError("CSV must contain name and email columns.")

        for row in reader:
            name = (row.get("name") or "").strip()
            email = (row.get("email") or "").strip()

            if not name or not email:
                raise ValueError("Every user must have a name and email.")

            users.append((name, email))

    # Connect to SQLite database
    connection = sqlite3.connect(DB_PATH)

    try:
        with connection:
            connection.execute("""
                CREATE TABLE IF NOT EXISTS users (
                    id INTEGER PRIMARY KEY AUTOINCREMENT,
                    name TEXT NOT NULL,
                    email TEXT NOT NULL UNIQUE
                )
            """)

            cursor = connection.executemany(
                "INSERT OR IGNORE INTO users (name, email) VALUES (?, ?)",
                users
            )

        print(f"{cursor.rowcount} new users imported successfully.")
        print(f"Total rows read from CSV: {len(users)}")

    finally:
        connection.close()


def main():

    parser = argparse.ArgumentParser(
        description="Import user details from CSV into SQLite."
    )

    parser.add_argument(
        "csv_file",
        nargs="?",
        type=Path,
        default=BASE_DIR / "users.csv"
    )

    args = parser.parse_args()

    if not args.csv_file.is_file():
        parser.error(f"CSV file not found: {args.csv_file}")

    try:
        import_users(args.csv_file)

    except (OSError, sqlite3.Error, ValueError) as error:
        parser.error(str(error))


if __name__ == "__main__":
    main()