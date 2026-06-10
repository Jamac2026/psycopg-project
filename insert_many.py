from db import get_connection

con = get_connection()
cursor = con.cursor()

books = [
    ("To Kill a Mockingbird", "Harper Lee", "fiction", 1960),
    ("1984", "George Orwell", "dystopia", 1949),
    ("The Great Gatsby", "F. Scott Fitzgerald", "fiction", 1925),
    ("A Brief History of Time", "Stephen Hawking", "science", 1988),
    ("The Alchemist", "Paulo Coelho", "fiction", 1988),
]

cursor.executemany("""
    INSERT INTO books (title, author, genre, year_published)
    VALUES (%s, %s, %s, %s)
""", books)

con.commit()
cursor.close()
con.close()

print("5 books inserted successfully")