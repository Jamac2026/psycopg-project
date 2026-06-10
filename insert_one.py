import psycopg2

con = psycopg2.connect(
    host='localhost',
    database='libary_db',
    user='postgres',
    port='5432'
)

cur = con.cursor()

cur.execute("""
    INSERT INTO books (title, author, genre, year_published)
    VALUES (%s, %s, %s, %s)
""", ("things fall apart", "chinua achebe", "fiction", 1960))

con.commit()
cur.close()
con.close()

print("one book inserted")