import requests
import sqlite3

url = "https://openlibrary.org/subjects/science_fiction.json?limit=5"

response = requests.get(url)
data = response.json()

connection = sqlite3.connect("books.db")
cursor = connection.cursor()

cursor.execute("""
CREATE TABLE IF NOT EXISTS books (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    title TEXT,
    author TEXT
)
""")

for book in data["works"]:
    title = book.get("title", "Unknown")
    authors = book.get("authors", [])
    author = authors[0]["name"] if authors else "Unknown"

    cursor.execute(
        "INSERT INTO books (title, author) VALUES (?, ?)",
        (title, author)
    )

connection.commit()

cursor.execute("SELECT title, author FROM books")

print("Books Retrieved from SQLite Database:")

for row in cursor.fetchall():
    print(row)

connection.close()