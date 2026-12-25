import requests
import sqlite3

API_URL = "https://openlibrary.org/search.json"


def fetch_books():
    params = {
        "q": "python",
        "limit": 20
    }

    try:
        response = requests.get(API_URL,params=params,timeout=10)
        response.raise_for_status()
        data = response.json()
        books = data.get("docs", [])
        print(f"Successfully fetched {len(books)} books.")
        return books

    except requests.exceptions.RequestException as error:
        print("API request failed:", error)
        return []

    except ValueError:
        print("Invalid JSON response.")
        return []

def create_database():
    connection = sqlite3.connect("assignment1/books.db")
    cursor = connection.cursor()
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS books (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            title TEXT NOT NULL,
            author TEXT,
            publication_year INTEGER
        )
    """)
    connection.commit()
    return connection


def store_books(connection, books):
    cursor = connection.cursor()
    records = []

    for book in books:
        title = book.get("title")
        authors = book.get("author_name", [])
        author = ", ".join(authors) if authors else "Unknown"
        publication_year = book.get("first_publish_year")

        if title:
            records.append((title, author, publication_year))

    cursor.executemany("""
        INSERT INTO books (title, author, publication_year)
        VALUES (?, ?, ?)
    """, records)

    connection.commit()


def display_books(connection):
    cursor = connection.cursor()
    cursor.execute("""
        SELECT id, title, author, publication_year
        FROM books
        ORDER BY id
    """)

    books = cursor.fetchall()
    print("\nStored Books:\n")

    for book in books:
        book_id, title, author, publication_year = book
        print(f"ID: {book_id}")
        print(f"Title: {title}")
        print(f"Author: {author}")
        print(f"Publication Year: {publication_year}")
        print("-" * 40)


def main():
    connection = None

    try:
        books = fetch_books()
        if not books:
            print("No books retrieved.")
            return

        connection = create_database()
        store_books(connection, books)
        display_books(connection)

    except sqlite3.Error as error:
        print("Database error:", error)

    finally:
        if connection:
            connection.close()
            print("\nDatabase connection closed.")


if __name__ == "__main__":
    main()


