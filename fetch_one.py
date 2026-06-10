from db import get_connection

con = get_connection()
cursor = con.cursor()

book_id = 1
cursor.execute("SELECT id, title, author FROM books WHERE id = %s", (book_id,))
row = cursor.fetchone()

if row:
    print(f"ID: {row[0]}, Title: {row[1]} - Author: {row[2]}")
else:
    print(f"No book found with id {book_id}")

cursor.close()
con.close()