import sqlite3

conn = sqlite3.connect("books.db")
cur = conn.cursor()

title = input("Enter Book Title: ")
copies = int(input("Enter Number of Copies: "))

cur.execute("SELECT * FROM books WHERE title=?", (title,))
book = cur.fetchone()

if book:
    print("\nBook Title:", book[1])
    print("Author:", book[2])
    print("Price:", book[3])

    total = book[3] * copies

    print("No. of Copies:", copies)
    print("Total Cost:", total)
else:
    print("Book not found")

conn.close()