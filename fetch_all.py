from db import get_connection
con = get_connection()
cursor = con.cursor()
cursor.execute("SELECT * FROM books")
rows = cursor.fetchall()
for row in rows:
    print(f"ID: {row[0]}, Title: {row[1]}, Author: {row[2]}, Genre: {row[3]}, Year: {row[4]}")
cursor.close()
con.close()    