import sqlite3

conn = sqlite3.connect("books.db")
cur = conn.cursor()

cur.execute("""
CREATE TABLE IF NOT EXISTS books(
    book_id INTEGER PRIMARY KEY AUTOINCREMENT,
    title TEXT,
    author TEXT,
    price REAL
)
""")

cur.execute("INSERT INTO books(title, author, price) VALUES('Think Python','Allen B. Downey',475)")
cur.execute("INSERT INTO books(title, author, price) VALUES('Python Crash Course','Eric Matthes',550)")
cur.execute("INSERT INTO books(title, author, price) VALUES('Learning Python','Mark Lutz',700)")

conn.commit()
conn.close()

print("Database Created")